import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'compare-kart-super-secret-key-998877'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///compare_kart.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
