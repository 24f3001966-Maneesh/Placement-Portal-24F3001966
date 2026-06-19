import os
from flask import Flask
from flask_cors import CORS
from flask_restful import Api
from werkzeug.security import generate_password_hash

from controllers import register_api
# Ensure jwt is defined in your extensions.py (jwt = JWTManager())
from extensions import db, jwt 
from models import User, Company, Student, Placement_drive, Placement

def create_admin(app):
    """Pass app as an argument to maintain a pure Application Factory pattern."""
    print('Admin creation started...')
    with app.app_context():
        admin_exists = User.query.filter_by(role='Admin').first()
        
        if not admin_exists:
            hashed_pw = generate_password_hash('123') # Change for production
            new_admin = User(username='IITM', password_hash=hashed_pw, role='Admin')
            db.session.add(new_admin)
            db.session.commit()
            print("Admin user created successfully!")
        else:
            print("Admin already exists.")

def create_app():
    app = Flask(__name__)
    
    # --- CORE CONFIGURATIONS ---
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///placement-portal.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    
    # --- SECURITY CONFIGURATIONS (MANDATORY FOR MAD-2) ---
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "super-secret-jwt-key-must-be-sooo-long-do-you-know-haha") # Required for token generation
    
    # --- INITIALIZE EXTENSIONS ---
    db.init_app(app)
    jwt.init_app(app)
    
    # Enable CORS to allow the VueJS SPA to communicate with this API
    CORS(app) 
    
    # --- REGISTER API ROUTES ---
    api = Api(app)
    register_api(api)

    # Initialize database tables
    with app.app_context():
        db.create_all()
        
    return app

if __name__ == "__main__":
    # Instantiate the app only when running the script directly
    app = create_app()
    create_admin(app) 
    app.run(debug=True, host="127.0.0.1", port=int(os.getenv("PORT", "5000")))