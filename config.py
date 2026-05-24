class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///superstore.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'superstore-secret-key'
