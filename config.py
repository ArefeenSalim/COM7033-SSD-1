import os
from datetime import timedelta
from dotenv import load_dotenv

# load environment variables
load_dotenv()


class Config:

    # load the application secret key
    SECRET_KEY = os.getenv("SECRET_KEY")

    # secure session configuration
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = False

    # session lifetime
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)

    # disable debug mode
    DEBUG = False

    # sqlite database configuration
    SQLALCHEMY_DATABASE_URI = "sqlite:///users.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False