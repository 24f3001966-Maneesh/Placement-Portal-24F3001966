from extensions import db

# ==================== MODELS ====================



class User(db.Model):
    __tablename__ = 'user'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False) 

    # One-to-One Relationships for profiles
    student_profile = db.relationship('Student', backref='user', uselist=False, cascade="all, delete-orphan")
    company_profile = db.relationship('Company', backref='user', uselist=False, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "role": self.role
        }

class Company(db.Model):
    __tablename__ = 'company'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True, nullable=False)
    company_name = db.Column(db.String(150), unique=True ,nullable=False)
    industry = db.Column(db.String(100), nullable=False)
    hr_contact = db.Column(db.String(20), unique=True, nullable=False) 
    hr_email = db.Column(db.String(150), unique=True, nullable=False) 
    website = db.Column(db.String(255))
    approval_status = db.Column(db.String(20), default='pending') 
    is_active = db.Column(db.Boolean, default=True) 

    drives = db.relationship('Placement_drive', backref='company', lazy=True, cascade="all, delete-orphan")
    placements = db.relationship('Placement', backref='company', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "company_name": self.company_name,
            "industry": self.industry,
            "hr_contact": self.hr_contact,
            "hr_email": self.hr_email,
            "website": self.website,
            "approval_status": self.approval_status,
            "is_active": self.is_active
        }

class Student(db.Model):
    __tablename__ = 'student'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True, nullable=False)
    student_name = db.Column(db.String(150), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    student_id_number = db.Column(db.String(50), unique=True, nullable=False) 
    contact_info = db.Column(db.String(20), unique=True, nullable=False) 
    student_email = db.Column(db.String(150), unique=True, nullable=False) 
    cgpa = db.Column(db.Float, default=0.0) 
    skills = db.Column(db.String(255)) # Added per requirements
    experience = db.Column(db.Text) # Added per requirements
    resume_path = db.Column(db.String(255)) 
    is_active = db.Column(db.Boolean, default=True) 
    applications = db.relationship('Application', backref='student', lazy=True, cascade="all, delete-orphan")
    placements = db.relationship('Placement', backref='student', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "student_name": self.student_name,
            "department": self.department,
            "student_id_number": self.student_id_number,
            "contact_info": self.contact_info,
            "student_email": self.student_email,
            "cgpa": self.cgpa,
            "skills": self.skills,
            "experience": self.experience,
            "resume_path": self.resume_path,
            "is_active": self.is_active
        }

class Placement_drive(db.Model):
    __tablename__ = 'placement_drive'
    
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'), nullable=False)
    drive_name = db.Column(db.String(150), nullable=False) 
    job_title = db.Column(db.String(150), nullable=False) 
    job_description = db.Column(db.Text, nullable=False) 
    skills_required = db.Column(db.String(255)) # Added per requirements
    eligibility_criteria = db.Column(db.Text) 
    salary = db.Column(db.Integer)
    location = db.Column(db.String(100))
    application_deadline = db.Column(db.Date, nullable=False) 
    status = db.Column(db.String(20), default='pending') 

    applications = db.relationship('Application', backref='drive', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "company_id": self.company_id,
            "drive_name": self.drive_name,
            "job_title": self.job_title,
            "job_description": self.job_description,
            "skills_required": self.skills_required,
            "eligibility_criteria": self.eligibility_criteria,
            "salary": self.salary,
            "location": self.location,
            "application_deadline": self.application_deadline.isoformat() if self.application_deadline else None,
            "status": self.status
        }

class Application(db.Model):
    __tablename__ = 'application'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    drive_id = db.Column(db.Integer, db.ForeignKey('placement_drive.id'), nullable=False)
    application_date = db.Column(db.DateTime, default=db.func.now())
    status = db.Column(db.String(20), default='Applied') 

    __table_args__ = (
        db.UniqueConstraint('student_id', 'drive_id', name='unique_student_application'),
    )

    def to_dict(self):
        return {
            "id": self.id,
            "student_id": self.student_id,
            "drive_id": self.drive_id,
            "application_date": self.application_date.isoformat() if self.application_date else None,
            "status": self.status
        }

class Placement(db.Model):
    __tablename__ = 'placement'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'), nullable=False)
    position = db.Column(db.String(150), nullable=False)
    salary = db.Column(db.Integer)
    joining_date = db.Column(db.Date)

    def to_dict(self):
        return {
            "id": self.id,
            "student_id": self.student_id,
            "company_id": self.company_id,
            "position": self.position,
            "salary": self.salary,
            "joining_date": self.joining_date.isoformat() if self.joining_date else None
        }
    

# END Of Models