import os
# from dotenv import load_dotenv
from flask import Flask
from flask_cors import CORS
from flask_restful import Api
from werkzeug.security import generate_password_hash

# load_dotenv()

from controllers import register_api
from extensions import db
from models import User, Company, Student, Placement_drive, Placement


def create_admin():
    print('admin creation started')
    with app.app_context():
        admin_exists = User.query.filter_by(role='Admin').first()
        
        if not admin_exists:
            hashed_pw = generate_password_hash('123') # You can change this password
            new_admin = User(username='IITM',password_hash=hashed_pw,role='Admin')
            db.session.add(new_admin)
            db.session.commit()
            print("Admin user created successfully!")
        else:
            print("Admin already exists.")

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///placement-portal.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False



    db.init_app(app)


    api = Api(app)
    register_api(api)


    with app.app_context():
        db.create_all()
    return app


app = create_app()

if __name__ == "__main__":
    create_admin()
    app.run(debug=True, host="127.0.0.1", port=int(os.getenv("PORT", "5000")))
    

