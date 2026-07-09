import os
from flask import Flask

# =======================================================
# 1. DEFINE THE APP FIRST (Global Scope for Celery)
# =======================================================
app = Flask(__name__)

# App Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///placement-portal.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "super-secret-jwt-key-must-be-sooo-long-do-you-know-haha")

# Redis Configuration for Caching
app.config['CACHE_TYPE'] = 'RedisCache'
app.config['CACHE_REDIS_URL'] = 'redis://localhost:6379/0'


# =======================================================
# 2. IMPORT EXTENSIONS & CONTROLLERS (After app is defined)
# =======================================================
from flask_cors import CORS
from flask_restful import Api
from werkzeug.security import generate_password_hash
from controllers.apis import register_api
from extensions import db, jwt, cache
from models import User, Company, Student, Placement_drive, Placement

# =======================================================
# 3. INITIALIZE EXTENSIONS
# =======================================================
cache.init_app(app)
db.init_app(app)
jwt.init_app(app)
CORS(app)

api = Api(app)
register_api(api)

# Create tables
with app.app_context():
    db.create_all()   

# =======================================================
# 4. ADMIN CREATION & SERVER RUN
# =======================================================
def create_admin(app_instance):
    print('Admin creation started...')
    with app_instance.app_context():
        admin_exists = User.query.filter_by(role='Admin').first()
        
        if not admin_exists:
            hashed_pw = generate_password_hash('123')
            new_admin = User(username='IITM', password_hash=hashed_pw, role='Admin')
            db.session.add(new_admin)
            db.session.commit()
            print("Admin user created successfully!")
        else:
            print("Admin already exists.")


if __name__ == "__main__":
    create_admin(app) 
    app.run(debug=True, host="127.0.0.1", port=int(os.getenv("PORT", "5000")))