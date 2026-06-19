from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt
from extensions import db
from models import Student, Placement_drive, Application

class StudentDashboardResource(Resource):
    @jwt_required()
    def get(self):
        # Fetch the claims directly as a dictionary
        claims = get_jwt()
        
        if claims.get('role') != 'Student': 
            return {"message": "Unauthorized"}, 403
        
        student = Student.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        available_drives = Placement_drive.query.filter_by(status='approved').all()
        
        total_applied = Application.query.filter_by(student_id=student.id).count()
        selected_count = Application.query.filter_by(student_id=student.id, status='selected').count()

        return {
            "student": student.to_dict(),
            "stats": {"applied": total_applied, "selected": selected_count},
            "available_drives": [d.to_dict() for d in available_drives]
        }, 200

class StudentApplyResource(Resource):
    @jwt_required()
    def post(self):
        claims = get_jwt()
        if claims.get('role') != 'Student': 
            return {"message": "Unauthorized"}, 403
        
        data = request.get_json()
        drive_id = data.get('drive_id')
        
        student = Student.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        drive = Placement_drive.query.get_or_404(drive_id)
        
        if Application.query.filter_by(student_id=student.id, drive_id=drive.id).first():
            return {"message": "Already applied for this drive"}, 409
            
        new_app = Application(student_id=student.id, drive_id=drive.id, status='Applied')
        db.session.add(new_app)
        db.session.commit()
        
        return {"message": "Application submitted successfully"}, 201

class StudentApplicationsResource(Resource):
    @jwt_required()
    def get(self):
        claims = get_jwt()
        if claims.get('role') != 'Student': 
            return {"message": "Unauthorized"}, 403
        
        student = Student.query.filter_by(user_id=claims.get('user_id')).first_or_404()
        apps = Application.query.filter_by(student_id=student.id).order_by(Application.id.desc()).all()
        
        return [a.to_dict() for a in apps], 200