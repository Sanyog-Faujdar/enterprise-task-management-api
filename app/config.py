from dotenv import load_dotenv
from urllib.parse import quote_plus
import os

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

    DATABASE_URL = os.getenv("DATABASE_URL")

    if DATABASE_URL:
        SQLALCHEMY_DATABASE_URI = DATABASE_URL
    else:
        USER = os.getenv("DB_USER")
        PASSWORD = quote_plus(os.getenv("DB_PASSWORD") or "")
        HOST = os.getenv("DB_HOST")
        PORT = os.getenv("DB_PORT")
        NAME = os.getenv("DB_NAME")

        SQLALCHEMY_DATABASE_URI = (
            f"postgresql://{USER}:{PASSWORD}@{HOST}:{PORT}/{NAME}"
        )

    SQLALCHEMY_TRACK_MODIFICATIONS = False