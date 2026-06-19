from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt
from extensions import db
from models import Company, Placement_drive, Application, Placement
from datetime import datetime

class CompanyDashboardResource(Resource):
    @jwt_required()
    def get(self):
        claims = get_jwt()
        if claims.get('role') != 'Company': 
            return {"message": "Unauthorized"}, 403
        
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        if company.approval_status != 'approved':
            return {"message": "Company pending approval"}, 403

        drives = Placement_drive.query.filter_by(company_id=company.id).all()
        return {
            "company": company.to_dict(),
            "active_drives": [d.to_dict() for d in drives if d.status != 'closed'],
            "closed_drives": [d.to_dict() for d in drives if d.status == 'closed']
        }, 200

class CompanyDriveResource(Resource):
    @jwt_required()
    def post(self):
        claims = get_jwt()
        if claims.get('role') != 'Company': 
            return {"message": "Unauthorized"}, 403
            
        company = Company.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        
        if not company.is_active:
            return {"message": "Company is blacklisted or inactive"}, 403

        data = request.get_json()
        deadline_date = datetime.strptime(data.get('application_deadline'), '%Y-%m-%d').date()

        new_drive = Placement_drive(
            company_id=company.id,
            drive_name=data.get('drive_name'),
            job_title=data.get('job_title'),
            job_description=data.get('job_description'),
            skills_required=data.get('skills_required', ''),
            eligibility_criteria=data.get('eligibility_criteria', ''),
            salary=int(data.get('salary', 0)),
            location=data.get('location', ''),
            application_deadline=deadline_date,
            status='pending' 
        )
        db.session.add(new_drive)
        db.session.commit()
        return {"message": "Drive created and pending admin approval"}, 201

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
        return [a.to_dict() for a in applications], 200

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