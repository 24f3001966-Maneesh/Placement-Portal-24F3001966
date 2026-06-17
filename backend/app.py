from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
import config
from models import db, User, Student, Company, Placement_drive, Placement
from datetime import datetime

app = Flask(__name__)
app.secret_key='123'  

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///placemet-portal.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False







