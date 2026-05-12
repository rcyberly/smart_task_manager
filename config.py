import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

class Config:
    # Everything below here MUST be indented by 4 spaces
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:RAJINDER@127.0.0.1:5432/task_manager_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv('SECRET_KEY') or 'some-secret-key'