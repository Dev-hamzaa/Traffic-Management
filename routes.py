from flask import Blueprint, render_template, redirect, jsonify, request
from controllers.user import  login_user_function
from models.user import User

main = Blueprint('main', __name__)

@main.route('/', methods=['GET'])
def home():
    return render_template('index.html')


@main.route('/login', methods=['POST'])
def login_user():
    result = login_user_function()
    if result['status'] == 'success':
        return jsonify(result)
    return jsonify(result)

@main.route('/admin', methods=['GET'])
def admin_dashboard():
    user_name = request.args.get('user_name')
    if not user_name:
        return redirect('/')
    return render_template('admin.html', name=user_name)
