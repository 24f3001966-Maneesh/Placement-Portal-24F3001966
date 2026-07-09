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
        
        drives = Placement_drive.query.filter_by(company_id=company.id).all()
        drives_data = [d.to_dict() for d in drives]
        active_drives = [d for d in drives_data if d['status'] != 'closed']
        closed_drives = [d for d in drives_data if d['status'] == 'closed']

        return {
            "company": company.to_dict(),
            "active_drives": active_drives,
            "closed_drives": closed_drives
        }, 200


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
        
        deadline_str = data.get('application_deadline')
        deadline_date = datetime.strptime(deadline_str, '%Y-%m-%d').date() if deadline_str else None

        new_drive = Placement_drive(
            company_id=company.id,
            drive_name=data.get('drive_name'),
            job_title=data.get('job_title'),
            job_description=data.get('description'), 
            skills_required=data.get('skills_required', ''),
            eligibility_criteria=str(data.get('min_cgpa', '')), 
            salary=float(data.get('salary', 0)), 
            location=data.get('location', ''),
            application_deadline=deadline_date,
            status='pending' 
        )
        db.session.add(new_drive)
        db.session.commit()
        return {"message": "Drive created and pending admin approval"}, 201


class CompanyDriveItemResource(Resource):
    @jwt_required()
    def get(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Company': return {"message": "Unauthorized"}, 403
        
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        drive = Placement_drive.query.get_or_404(drive_id)
        
        if drive.company_id != company.id: return {"message": "Unauthorized"}, 403

        drive_dict = drive.to_dict()
        drive_dict['description'] = drive.job_description
        drive_dict['min_cgpa'] = drive.eligibility_criteria
        
        return { "drive":drive_dict }, 200

    @jwt_required()
    def put(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Company': return {"message": "Unauthorized"}, 403
        
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        drive = Placement_drive.query.get_or_404(drive_id)
        if drive.company_id != company.id: return {"message": "Unauthorized"}, 403
        
        data = request.get_json()

        deadline_str = data.get('application_deadline')
        deadline_date = datetime.strptime(deadline_str, '%Y-%m-%d').date() 

        data = request.get_json()
        drive.drive_name = data.get('drive_name', drive.drive_name)
        drive.job_title = data.get('job_title', drive.job_title)
        drive.job_description = data.get('description', drive.job_description)
        drive.salary = float(data.get('salary', drive.salary))
        drive.location = data.get('location', drive.location)
        drive.eligibility_criteria = str(data.get('min_cgpa', drive.eligibility_criteria))
        drive.application_deadline = deadline_date 
        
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
        
        new_status = data.get('status')
        drive.status = new_status
            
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
        
        results = []
        for app in applications:
            app_dict = app.to_dict()
            
            student = Student.query.get(app.student_id)
            
            if student:
                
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
                    salary=drive.salary,)
                db.session.add(placement)

        db.session.commit()
        return {"message": f"Application updated to {new_status}"}, 200
