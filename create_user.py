from app import create_app, db
from werkzeug.security import generate_password_hash

app = create_app()
with app.app_context():
    name = "Admin"
    email = "admin@traffic.com"
    password = generate_password_hash("admin123")
    
    try:
        # Correct way to insert in SQLAlchemy 2.0+
        from sqlalchemy import text
        db.session.execute(
            text("INSERT INTO users (name, email, password) VALUES (:name, :email, :password)"),
            {"name": name, "email": email, "password": password}
        )
        db.session.commit()
        print("✅ Admin user created successfully!")
        print(f"   Email: {email}")
        print(f"   Password: admin123")
    except Exception as e:
        db.session.rollback()
        if "Duplicate" in str(e):
            print("⚠️  User already exists!")
        else:
            print(f"❌ Error: {e}")