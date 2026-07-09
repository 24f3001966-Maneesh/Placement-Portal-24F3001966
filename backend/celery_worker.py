import os
import sys

# --- CRITICAL FIX FOR macOS/LINUX FORKED WORKERS ---
# This forces the child worker processes to look in the current 'backend' directory for files.
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))


import csv
import io
from celery import Celery
from celery.schedules import crontab
from mail_service import send_email, send_email_with_attachment

# Import your Flask app and DB models so Celery can query the database

from models import Student, Placement_drive, Company, Application
from extensions import db

celery_app = Celery('tasks', broker='redis://localhost:6379/0')

celery_app.conf.update(
    timezone="Asia/Kolkata",
    enable_utc=False
)

# =====================================================================
# 1. EXPLICIT JOB (Triggered by the Student UI)
# =====================================================================

@celery_app.task()
def export_student_applications(student_id, student_email):
    """Explicit Job: Generates a CSV of application history and emails it."""
    from app import app
    with app.app_context():
        # Query the detailed application history
        history = db.session.query(Application, Placement_drive, Company).join(
            Placement_drive, Application.drive_id == Placement_drive.id
        ).join(
            Company, Placement_drive.company_id == Company.id
        ).filter(Application.student_id == student_id).all()

        # Build the CSV in memory
        si = io.StringIO()
        cw = csv.writer(si)
        cw.writerow(['Student ID', 'Company Name', 'Drive Title', 'Application Status', 'Date Applied'])

        for app_obj, drive, comp in history:
            cw.writerow([
                app_obj.student_id,
                comp.company_name,
                drive.job_title,
                app_obj.status,
                str(app_obj.application_date)
            ])

        csv_content = si.getvalue().encode('utf-8')
        html_msg = "<h2>Your Application Export is Ready</h2><p>Please find attached your requested application history in CSV format.</p>"
        
        send_email_with_attachment(
            to=student_email,
            subject="Your Placement Applications CSV Export",
            html_body=html_msg,
            filename="my_applications_export.csv",
            file_content=csv_content
        )

    return f"Export CSV successfully sent to {student_email}"


# =====================================================================
# 2. IMPLICIT JOBS (Scheduled by Celery Beat)
# =====================================================================

@celery_app.task()
def daily_drive_reminder():
    """Implicit Job: Runs daily to notify active students about new drives."""
    from app import app
    with app.app_context():
        active_drives = Placement_drive.query.filter_by(status='approved').all()
        if not active_drives:
            return "No active drives today."

        active_students = Student.query.filter_by(is_active=True).all()
        drive_list_html = "".join([f"<li><b>{d.job_title}</b> - ₹{d.salary} LPA</li>" for d in active_drives])

        for student in active_students:
            html_body = f"<h2>Hello {student.student_name},</h2><p>Current active drives:</p><ul>{drive_list_html}</ul>"
            send_email(student.student_email, "Daily Placement Opportunities", html_body)
            
    return f"Daily reminder sent to {len(active_students)} students."


@celery_app.task()
def monthly_admin_report():
    """Implicit Job: Runs on the 1st of every month to send a report to the Admin."""
    from app import app
    with app.app_context():
        total_students = Student.query.count()
        total_companies = Company.query.filter_by(approval_status='approved').count()
        total_placements = Application.query.filter_by(status='selected').count()
        

        html_body = f"""
        <h2>Monthly System Report</h2>
        <ul>
            <li>Total Students: {total_students}</li>
            <li>Approved Companies: {total_companies}</li>
            <li>Total Placements: {total_placements}</li>
        </ul>
        """
        send_email("admin@placementportal.com", "Monthly System Report", html_body)

    return "Monthly report sent to Admin."


# =====================================================================
# CELERY BEAT SCHEDULE
# =====================================================================
celery_app.conf.beat_schedule = {
    'daily-student-reminder': {
        'task': 'celery_worker.daily_drive_reminder',
        'schedule': crontab(hour=12, minute=59) # Every day at 6:00 PM
    },
    'monthly-admin-report': {
        'task': 'celery_worker.monthly_admin_report',
        'schedule': crontab(hour=12, minute=59)
        # 'schedule': crontab(minute=0, hour=8, day_of_month=1) # 1st of every month at 8:00 AM
    }
}