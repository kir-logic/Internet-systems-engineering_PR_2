from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_httpauth import HTTPBasicAuth
from flask import jsonify

db = SQLAlchemy()
ma = Marshmallow()
auth = HTTPBasicAuth()


@auth.get_password
def get_password(username):
    if username == 'user':
        return 'money'
    return None


@auth.error_handler
def unauthorized():
    return jsonify({
        "success": False,
        "error": "Unauthorized access"
    }), 401