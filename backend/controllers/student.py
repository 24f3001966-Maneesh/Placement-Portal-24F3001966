from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt
from extensions import db
from models import Student, Placement_drive, Application, Company
from datetime import datetime

class StudentDashboardResource(Resource):
    @jwt_required()
    def get(self):
        claims = get_jwt()
        if claims.get('role') != 'Student': return {"message": "Unauthorized"}, 403
        
        student = Student.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        
        total_applied = Application.query.filter_by(student_id=student.id).count()
        total_selected = Application.query.filter_by(student_id=student.id, status='selected').count()
        
        active_drives = db.session.query(Placement_drive, Company.company_name).join(Company, Placement_drive.company_id == Company.id).filter(Placement_drive.status == 'approved').all()

        drives_data = []
        for drive, comp_name in active_drives:
            d_dict = drive.to_dict()
            d_dict['company_name'] = comp_name
            drives_data.append(d_dict)

        return {
            "student": student.to_dict(),
            "stats": {"applied": total_applied, "selected": total_selected},
            "available_drives": drives_data}, 200

class StudentProfileResource(Resource):
    @jwt_required()
    def put(self):
        claims = get_jwt()
        if claims.get('role') != 'Student': return {"message": "Unauthorized"}, 403
            
        student = Student.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        data = request.get_json()

        student.student_email = data.get('student_email', student.student_email)
        student.contact_info = data.get('contact_info', student.contact_info)
        student.cgpa = float(data.get('cgpa', student.cgpa))
        student.resume_path = data.get('resume_path', student.resume_path)
        
        db.session.commit()
        return {"message": "Profile updated successfully"}, 200

class StudentDriveItemResource(Resource):
    @jwt_required()
    def get(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Student': return {"message": "Unauthorized"}, 403
        
        student = Student.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        drive = Placement_drive.query.get_or_404(drive_id)
        company = Company.query.get(drive.company_id)
        
        
        has_applied = Application.query.filter_by(student_id=student.id, drive_id=drive.id).first() is not None

        drive_dict = drive.to_dict()
        drive_dict['company_name'] = company.company_name 
        drive_dict['has_applied'] = has_applied

        return {
            "drive": drive_dict,
            "student_cgpa": student.cgpa,
            "student_is_active": student.is_active
        }, 200

class StudentApplyResource(Resource):
    @jwt_required()
    def post(self):
        claims = get_jwt()
        if claims.get('role') != 'Student': return {"message": "Unauthorized"}, 403
        
        student = Student.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        if not student.is_active:
            return {"message": "You are blacklisted and cannot apply."}, 403

        data = request.get_json()
        drive_id = data.get('drive_id')
        drive = Placement_drive.query.get_or_404(drive_id)
        
        
        if float(student.cgpa) < float(drive.eligibility_criteria):
            return {"message": "CGPA does not meet minimum requirements."}, 400
            
        if Application.query.filter_by(student_id=student.id, drive_id=drive.id).first():
            return {"message": "Already applied to this drive."}, 400

        new_app = Application(
            student_id=student.id,
            drive_id=drive.id,
            status='Applied',
            application_date=datetime.now().date()
        )
        db.session.add(new_app)
        db.session.commit()
        
        return {"message": "Application successful!"}, 201

class StudentApplicationHistoryResource(Resource):
    @jwt_required()
    def get(self):
        claims = get_jwt()
        if claims.get('role') != 'Student': return {"message": "Unauthorized"}, 403
        
        student = Student.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        
        
        history = db.session.query(Application, Placement_drive, Company).join(Placement_drive, Application.drive_id == Placement_drive.id).join(Company, Placement_drive.company_id == Company.id).filter(Application.student_id == student.id).order_by(Application.application_date.desc()).all()

        results = []
        for app, drive, comp in history:
            results.append({
                "id": app.id,
                "company_name": comp.company_name,
                "job_title": drive.job_title,
                "status": app.status,
                "application_date": str(app.application_date)
            })

        return results, 200
    
class StudentExportResource(Resource):
    @jwt_required()
    def post(self):
        claims = get_jwt()
        if claims.get('role') != 'Student': 
            return {"message": "Unauthorized"}, 403
        
        student = Student.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        

        from celery_worker import export_student_applications,monthly_admin_report
        # TRIGGER THE CELERY JOB (The .delay() method pushes it to Redis instantly)
        export_student_applications.delay(student.id, student.student_email)
        monthly_admin_report()
        # Immediately return a 202 Accepted status so the UI doesn't hang
        return {"message": "Export job started! You will receive an email with the CSV attachment shortly."}, 202    