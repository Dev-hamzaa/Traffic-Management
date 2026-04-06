from flask import request
from models.user import User
import sys


def login_user_function():
    if request.method == "POST":
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()

        if not user:
            return {'status': 'failure', 'message': 'Invalid email'}
        elif user.password != password:
            return {'status': 'failure', 'message': 'Invalid password'}
        else:
            return {'status': 'success', 'redirect': '/admin', 'user_name': user.name}


