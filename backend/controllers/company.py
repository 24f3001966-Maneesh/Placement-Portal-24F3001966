from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt
from extensions import db
from models import Company, Placement_drive, Application, Placement ,Student
from datetime import datetime

class CompanyDashboardResource(Resource):
    @jwt_required()
    def get(self):
        claims = get_jwt()
        if claims.get('role') != 'Company': 
            return {"message": "Unauthorized"}, 403
        
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        
        # We don't want to block the dashboard load if pending, just limit their actions
        # We let the frontend handle the visual lockdown based on approval_status
        drives = Placement_drive.query.filter_by(company_id=company.id).all()
        return {
            "company": company.to_dict(),
            "active_drives": [d.to_dict() for d in drives if d.status != 'closed'],
            "closed_drives": [d.to_dict() for d in drives if d.status == 'closed']
        }, 200

# NEW: Profile Management
class CompanyProfileResource(Resource):
    @jwt_required()
    def put(self):
        claims = get_jwt()
        if claims.get('role') != 'Company': 
            return {"message": "Unauthorized"}, 403
            
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        data = request.get_json()

        company.industry = data.get('industry', company.industry)
        company.hr_contact = data.get('hr_contact', company.hr_contact)
        company.hr_email = data.get('hr_email', company.hr_email)
        company.website = data.get('website', company.website)
        
        db.session.commit()
        return {"message": "Profile updated successfully"}, 200

class CompanyDriveResource(Resource):
    @jwt_required()
    def post(self):
        claims = get_jwt()
        if claims.get('role') != 'Company': 
            return {"message": "Unauthorized"}, 403
            
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        
        if not company.is_active or company.approval_status != 'Approved':
            return {"message": "Company is not approved or inactive"}, 403

        data = request.get_json()
        
        # Handle deadline safely (if frontend doesn't send it, default to None or future)
        deadline_str = data.get('application_deadline')
        deadline_date = datetime.strptime(deadline_str, '%Y-%m-%d').date() if deadline_str else None

        new_drive = Placement_drive(
            company_id=company.id,
            drive_name=data.get('drive_name'),
            job_title=data.get('job_title'),
            job_description=data.get('description'), # Mapped from frontend 'description'
            skills_required=data.get('skills_required', ''),
            eligibility_criteria=str(data.get('min_cgpa', '')), # Mapped from frontend 'min_cgpa'
            salary=float(data.get('salary', 0)), # Ensured float conversion
            location=data.get('location', ''),
            application_deadline=deadline_date,
            status='pending' 
        )
        db.session.add(new_drive)
        db.session.commit()
        return {"message": "Drive created and pending admin approval"}, 201

# NEW: Single Drive Management (Get, Edit, Status Toggle)
class CompanyDriveItemResource(Resource):
    @jwt_required()
    def get(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Company': return {"message": "Unauthorized"}, 403
        
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        drive = Placement_drive.query.get_or_404(drive_id)
        
        if drive.company_id != company.id: return {"message": "Unauthorized"}, 403

        # Return dict mapping backend fields to frontend expectations
        drive_dict = drive.to_dict()
        drive_dict['description'] = drive.job_description
        drive_dict['min_cgpa'] = drive.eligibility_criteria
        return drive_dict, 200

    @jwt_required()
    def put(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Company': return {"message": "Unauthorized"}, 403
        
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        drive = Placement_drive.query.get_or_404(drive_id)
        if drive.company_id != company.id: return {"message": "Unauthorized"}, 403
        
        data = request.get_json()
        drive.drive_name = data.get('drive_name', drive.drive_name)
        drive.job_title = data.get('job_title', drive.job_title)
        drive.job_description = data.get('description', drive.job_description)
        drive.salary = float(data.get('salary', drive.salary))
        drive.location = data.get('location', drive.location)
        drive.eligibility_criteria = str(data.get('min_cgpa', drive.eligibility_criteria))
        
        db.session.commit()
        return {"message": "Drive updated successfully"}, 200

    @jwt_required()
    def patch(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Company': return {"message": "Unauthorized"}, 403
        
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        drive = Placement_drive.query.get_or_404(drive_id)
        if drive.company_id != company.id: return {"message": "Unauthorized"}, 403
        
        data = request.get_json()
        
        # Used for reopening/closing drives from the dashboard
        if 'status' in data:
            drive.status = data['status']
            
        db.session.commit()
        return {"message": "Drive status updated"}, 200



class CompanyApplicationManagementResource(Resource):
    @jwt_required()
    def get(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Company': 
            return {"message": "Unauthorized"}, 403
        
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        drive = Placement_drive.query.get_or_404(drive_id)
        
        if drive.company_id != company.id: 
            return {"message": "Unauthorized"}, 403
        
        applications = Application.query.filter_by(drive_id=drive.id).all()
        
        # --- NEW LOGIC: Merge Student Data into the Application Data ---
        results = []
        for app in applications:
            app_dict = app.to_dict()
            
            # Fetch the actual student record using the foreign key
            student = Student.query.get(app.student_id)
            
            if student:
                # Inject the student's details directly into the dictionary so Vue can read them
                app_dict['student_name'] = student.student_name
                app_dict['department'] = student.department
                app_dict['student_id_number'] = student.student_id_number
                app_dict['cgpa'] = student.cgpa
            
            results.append(app_dict)
            
        return results, 200

    @jwt_required()
    def patch(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Company': 
            return {"message": "Unauthorized"}, 403
        
        data = request.get_json()
        app_id = data.get('application_id')
        new_status = data.get('status')
        
        application = Application.query.get_or_404(app_id)
        drive = Placement_drive.query.get_or_404(drive_id)
        
        application.status = new_status
        
        if new_status.lower() == 'selected':
            existing_placement = Placement.query.filter_by(student_id=application.student_id, company_id=drive.company_id).first()
            if not existing_placement:
                placement = Placement(
                    student_id=application.student_id,
                    company_id=drive.company_id,
                    position=drive.job_title,
                    salary=drive.salary,
                    joining_date=datetime.now().date()
                )
                db.session.add(placement)

        db.session.commit()
        return {"message": f"Application updated to {new_status}"}, 200
