from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt
from extensions import db
from models import User, Student, Company, Placement_drive, Application, Placement

class AdminDashboardResource(Resource):
    @jwt_required()
    def get(self):
        claims = get_jwt()
        if claims.get('role') != 'Admin': 
            return {"message": "Unauthorized"}, 403
        
        return {
            "total_students": Student.query.count(),
            "active_students": Student.query.filter_by(is_active=True).count(),
            "total_companies": Company.query.count(),
            "pending_companies": Company.query.filter_by(approval_status='pending').count(),
            "total_drives": Placement_drive.query.count(),
            "pending_drives": Placement_drive.query.filter_by(status='pending').count(),
            "total_applications": Application.query.count(),
            "total_placements": Placement.query.count()
        }, 200

class AdminCompanyManagementResource(Resource):
    @jwt_required()
    def get(self):
        claims = get_jwt()
        if claims.get('role') != 'Admin': 
            return {"message": "Unauthorized"}, 403
        
        search_query = request.args.get('search', '')
        query = Company.query
        if search_query:
            query = query.filter(Company.company_name.contains(search_query))
            
        return [c.to_dict() for c in query.all()], 200

    @jwt_required()
    def patch(self, company_id):
        claims = get_jwt()
        if claims.get('role') != 'Admin': 
            return {"message": "Unauthorized"}, 403
        
        company = Company.query.get_or_404(company_id)
        data = request.get_json()
        action = data.get('action')

        if action == 'approve':
            company.approval_status = 'approved'
        elif action == 'reject':
            user = User.query.get(company.user_id)
            db.session.delete(company)
            if user: db.session.delete(user)
        elif action == 'toggle_active':
            company.is_active = not company.is_active
            
        db.session.commit()
        return {"message": f"Company action '{action}' executed successfully"}, 200

class AdminDriveManagementResource(Resource):
    @jwt_required()
    def get(self):
        claims = get_jwt()
        if claims.get('role') != 'Admin': 
            return {"message": "Unauthorized"}, 403
            
        drives = Placement_drive.query.all()
        result = []
        for d in drives:
            drive_data = d.to_dict()
            # Manually inject the company name into the dictionary
            drive_data['company_name'] = d.company.company_name  
            result.append(drive_data)
            
        return result, 200

    @jwt_required()
    def patch(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Admin': 
            return {"message": "Unauthorized"}, 403
        
        drive = Placement_drive.query.get_or_404(drive_id)
        action = request.get_json().get('action')
        
        if action in ['approved', 'rejected', 'closed']:
            drive.status = action
            db.session.commit()
            return {"message": f"Drive status updated to {action}"}, 200
        return {"message": "Invalid action"}, 400
    

class AdminDriveApplicationsResource(Resource):
    @jwt_required()
    def get(self, drive_id):
        claims = get_jwt()
        if claims.get('role') != 'Admin': 
            return {"message": "Unauthorized"}, 403
            
        drive = Placement_drive.query.get_or_404(drive_id)
        applications = Application.query.filter_by(drive_id=drive_id).all()
        
        # Serialize applications and explicitly attach student details
        app_data = []
        for app in applications:
            app_dict = app.to_dict()
            student = Student.query.get(app.student_id)
            if student:
                app_dict['student_name'] = student.student_name
                app_dict['student_email'] = student.student_email
                app_dict['student_id_number'] = student.student_id_number
                app_dict['department'] = student.department
                app_dict['cgpa'] = student.cgpa
            app_data.append(app_dict)
            
        # Serialize drive and attach company name
        drive_info = drive.to_dict()
        drive_info['company_name'] = drive.company.company_name if drive.company else "Unknown"

        return {
            "drive": drive_info,
            "applications": app_data
        }, 200    