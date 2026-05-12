import os
from flask import Flask, render_template
from flask_socketio import SocketIO
from flask_login import LoginManager
from database.models import db, User
from routes.auth import auth_bp
from routes.task import task_bp
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:RAJINDER@127.0.0.1:5432/task_manager_db'

# Debugging: Print the URI to verify it's loading from .env
print(f"Connecting to: {app.config['SQLALCHEMY_DATABASE_URI']}")

# Initialize Extensions
db.init_app(app)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(task_bp)

@app.route('/')
def index():
    return render_template('dashboard.html')

@socketio.on('task_change')
def handle_task_change(data):
    socketio = SocketIO(app, cors_allowed_origins="*")

if __name__ == '__main__':
    with app.app_context():
        try:
            db.create_all()
            print("Database tables created successfully!")
        except Exception as e:
            print(f"Error creating database: {e}")
            
    socketio.run(app, debug=True)