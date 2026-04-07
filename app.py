from flask import Flask
from configure import Configure
from extensions import db
from flask_migrate import Migrate
from routes import main

def create_app():
    app = Flask(__name__)
    app.config.from_object(Configure)
    register_resources(app)
    register_extensions(app)
    return app

def register_extensions(app):
    db.init_app(app)
    migrate = Migrate(app, db)

def register_resources(app):
    app.register_blueprint(main)

if __name__ == '__main__':
    app = create_app()
    with app.app_context(): db.engine.connect(); print("\n✅ Database Connected to test123!\n")
    app.run('127.0.0.1', 5000)
