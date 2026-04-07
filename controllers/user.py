from flask import request
from models.user import User
import sys
from werkzeug.security import check_password_hash

def login_user_function():
    if request.method == "POST":
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()
        print(user)
        
        if not user:
            return {'status': 'failure', 'message': 'Invalid email'}
        elif not check_password_hash(user.password, password):  # This verifies the hash
            return {'status': 'failure', 'message': 'Invalid password'}
        else:
            return {'status': 'success', 'redirect': '/admin', 'user_name': user.name}