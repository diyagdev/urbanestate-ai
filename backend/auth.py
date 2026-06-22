from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models import db, User
from functools import wraps

auth_bp = Blueprint('auth', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("user_id"):
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(*roles):
    def decorator(f):
        @wraps(f)
        @login_required
        def decorated_function(*args, **kwargs):
            user_id = session.get("user_id")
            user = User.query.get(user_id) if user_id else None
            if not user or user.role not in roles:
                flash('You do not have permission to access this page.', 'danger')
                return redirect(url_for('main.dashboard'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        role = request.form.get('role', 'Buyer')
        
        # Validation
        if not all([name, email, password, confirm_password]):
            flash('All fields are required.', 'danger')
            return render_template('auth/register.html')
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return render_template('auth/register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long.', 'danger')
            return render_template('auth/register.html')
        
        # Check if user already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('Email already registered.', 'danger')
            return render_template('auth/register.html')
        
        # Create new user
        user = User(name=name, email=email, role=role)
        user.set_password(password)
        
        try:
            db.session.add(user)
            db.session.commit()
            flash('Registration successful! Please log in.', 'success')
            return redirect(url_for('auth.login'))
        except Exception as e:
            db.session.rollback()
            flash('Registration failed. Please try again.', 'danger')
            return render_template('auth/register.html')
    
    return render_template('auth/register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    from flask import request, session, redirect, render_template, url_for
    from models import User

    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            session.clear()
            session["user_id"] = user.id
            session["user_role"] = user.role

            if user.role == "Admin":
                return redirect(url_for("main.dashboard"))

            elif user.role == "Agent":
                return redirect(url_for("main.dashboard"))

            else:
                return redirect(url_for("main.dashboard"))

    return render_template("auth/login.html")

@auth_bp.route('/forgot-password')
def forgot_password():
    return render_template("auth/forgot_password.html")

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('main.home'))

@auth_bp.route('/profile')
def profile():
    if not session.get("user_id"):
        return redirect("/auth/login")
    
    user = User.query.get(session.get('user_id'))
    return render_template('auth/profile.html', user=user)

@auth_bp.route('/profile/update', methods=['POST'])
def update_profile():
    if not session.get("user_id"):
        return redirect("/auth/login")
    
    user = User.query.get(session.get('user_id'))
    
    name = request.form.get('name')
    phone = request.form.get('phone')
    
    if name:
        user.name = name
    if phone:
        user.phone = phone
    
    try:
        db.session.commit()
        session["user_name"] = user.name
        flash('Profile updated successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Profile update failed. Please try again.', 'danger')
    
    return redirect(url_for('auth.profile'))

@auth_bp.route('/change-password', methods=['POST'])
def change_password():
    if not session.get("user_id"):
        return redirect("/auth/login")
    
    user = User.query.get(session.get('user_id'))
    
    current_password = request.form.get('current_password')
    new_password = request.form.get('new_password')
    confirm_password = request.form.get('confirm_password')
    
    if not user.check_password(current_password):
        flash('Current password is incorrect.', 'danger')
        return redirect(url_for('auth.profile'))
    
    if new_password != confirm_password:
        flash('New passwords do not match.', 'danger')
        return redirect(url_for('auth.profile'))
    
    if len(new_password) < 6:
        flash('New password must be at least 6 characters long.', 'danger')
        return redirect(url_for('auth.profile'))
    
    user.set_password(new_password)
    
    try:
        db.session.commit()
        flash('Password changed successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Password change failed. Please try again.', 'danger')
    
    return redirect(url_for('auth.profile'))
