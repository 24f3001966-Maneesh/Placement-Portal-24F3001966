from flask import request
from flask_restful import Resource
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db
from models import User, Student, Company

class RegisterResource(Resource):
    def post(self):
        data = request.get_json()
        
        if User.query.filter_by(username=data.get('username')).first():
            return {"message": "Username already exists"}, 409

        user = User(
            username=data.get('username'),
            password_hash=generate_password_hash(data.get('password')),
            role=data.get('role')
        )
        db.session.add(user)
        db.session.flush()

        if user.role == 'Student':
            if Student.query.filter_by(student_id_number=data.get('student_id_number')).first():
                return {"message": "Student ID already registered"}, 409
            
            student = Student(
                user_id=user.id,
                student_name=data.get('student_name'),
                department=data.get('department'),
                student_id_number=data.get('student_id_number'),
                contact_info=data.get('contact_info'),
                student_email=data.get('student_email'),
                cgpa=float(data.get('cgpa', 0.0)),
                skills=data.get('skills', ''),
                experience=data.get('experience', ''),
                resume_path=data.get('resume_path', '')
            )
            db.session.add(student)
            
        elif user.role == 'Company':
            if Company.query.filter_by(company_name=data.get('company_name')).first():
                return {"message": "Company name already registered"}, 409
                
            company = Company(
                user_id=user.id,
                company_name=data.get('company_name'),
                industry=data.get('industry'),
                hr_contact=data.get('hr_contact'),
                hr_email=data.get('hr_email'),
                website=data.get('website', '')
            )
            db.session.add(company)

        db.session.commit()
        return {"message": "Registration successful"}, 201

class LoginResource(Resource):
    def post(self):
        data = request.get_json()
        user = User.query.filter_by(username=data.get('username')).first()
        
        # If they were rejected (deleted), they will get stopped right here:
        if not user or not check_password_hash(user.password_hash, data.get('password')):
            return {"message": "Invalid credentials"}, 401

        # --- STRICT COMPANY PENDING CHECK ---
        if user.role == 'Company':
            company = Company.query.filter_by(user_id=user.id).first()
            if company and company.approval_status == 'pending':
                # Blocks login if they are still sitting in the Admin's queue
                return {"message": "Please wait for Admin approval to log in."}, 403
        # -------------------------------------

        # Generate token only if checks pass
        access_token = create_access_token(
            identity=str(user.username),
            additional_claims={"user_id": user.id, "role": user.role}
        )
        
        return {"access_token": access_token, "role": user.role, "username": user.username}, 200
