 # FYP Defense - Traffic Control System

This is a Flask-based web application for traffic control signal optimization, incorporating machine learning models for signal timing adjustments.

## Tech Stack
- **Backend**: Flask (Python web framework)
- **Database**: MySQL with SQLAlchemy ORM and PyMySQL driver
- **Migrations**: Alembic (via Flask-Migrate)
- **Frontend**: Jinja2 templates (HTML/CSS)
- **Machine Learning**: PyTorch (pre-trained model for traffic control)
- **Development**: Jupyter Notebooks for data analysis and training

## Prerequisites
- Python 3.8+ installed on your system
- MySQL server running (default port 3306; configured for 3308 in this project)
- Virtual environment support

## Setup Instructions

### 1. Clone or Extract the Project
Ensure the project files are in your desired directory (e.g., `C:\Users\Hamza\Downloads\FYP Defense\FYP Defense`).

### 2. Set Up Virtual Environment
If the `testenv/` folder is missing or corrupted, recreate it:

```bash
# Remove old venv if exists
rmdir /s testenv

# Create new virtual environment
python3 -m venv testenv


# Activate the virtual environment
testenv\Scripts\activate
# For Linux 
source testenv/bin/activate
```

### 3. Install Dependencies
With the virtual environment activated:

```bash
pip install flask flask-sqlalchemy flask-migrate pymysql
pip install opencv-python ultralytics torch torchvision
```

### 4. Configure Database
- Ensure MySQL is installed and running on port 3308.
- Create a database named `test123` (or update `configure.py` with your credentials).
- Linux:
    sudo mysql -u root -e "CREATE DATABASE IF NOT EXISTS test123;"
    sudo mysql -u root -e "SHOW DATABASES;"
- Default connection: `mysql+pymysql://root:@127.0.0.1:3306/test123`

### 5. Run Database Migrations
Set the Flask app and apply migrations:

```bash
set FLASK_APP=app.py
flask db upgrade
```

This will create/update the database tables based on the models.
# Check all tables in your database
sudo mysql -u root -e "USE test123; SHOW TABLES; SELECT * FROM users;"

### 6. Run the Application
Start the Flask development server:

```bash
python app.py
```

The app will be available at `http://127.0.0.1:5000`.

- Home page: `/`
- Login: `/login` (POST)
- Admin dashboard: `/admin?user_name=<name>`

## Project Structure
- `app.py`: Main Flask application
- `configure.py`: Configuration settings (database URI, debug mode)
- `extensions.py`: Flask extensions (SQLAlchemy)
- `routes.py`: URL routes and handlers
- `models/`: Database models (e.g., User)
- `controllers/`: Business logic (e.g., user login)
- `templates/`: HTML templates
- `static/`: CSS, images, videos
- `migrations/`: Database migration files
- `testenv/`: Virtual environment (recreated if needed)
- Notebooks: Jupyter files for ML experimentation (signal adjustment, training)

## Additional Notes
- The app runs in debug mode by default.
- For production, use a WSGI server like Gunicorn and disable debug.
- The PyTorch model (`TrafficControlBestModel.pt`) is pre-trained; retrain via notebooks if needed.
- If you encounter path issues with the virtual environment, recreate it as described.

## Troubleshooting
- **Flask command not found**: Ensure virtual environment is activated.
- **Database connection error**: Verify MySQL is running and credentials in `configure.py` are correct.
- **Port issues**: Change port in `app.py` if 5000 is in use.
- **Venv corruption**: Recreate the virtual environment as shown.

For questions or issues, refer to the code or Flask documentation.