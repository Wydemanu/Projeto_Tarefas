from flask import Flask
from flask_sqlalcheny import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK MODIFICATIONS'] = False

db = SQLAlchemy(app)



class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True, nullabel=True)
    password = db.Column(db.String(20), unique=True, nullabel=True)
    tasks = db.relationship('Task', backref = 'user', lazy=True)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default='Pendente')
    user_id = db.Column(db.Integer, db.ForeginKey('user.id'), nullable=False)

if __name__ == '__main__':
    if not os.path.exists("database.db"):
        with app.app_context()
