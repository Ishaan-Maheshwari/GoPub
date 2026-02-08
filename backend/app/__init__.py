from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    # Explicitly allow frontend origin with correct regex
    CORS(app, supports_credentials=True, resources={r"/*": {"origins": ["http://localhost:5173", "http://127.0.0.1:5173"]}})
    login_manager.init_app(app)

    from app import routes, models
    app.register_blueprint(routes.bp)

    from app.api.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')

    from app.api.curriculum import bp as curriculum_bp
    app.register_blueprint(curriculum_bp, url_prefix='/api/curriculum')

    from app.api.lesson_card import bp as lesson_card_bp
    app.register_blueprint(lesson_card_bp, url_prefix='/api')

    from app.api.audio import bp as audio_bp
    app.register_blueprint(audio_bp, url_prefix='/api')

    from app.api.publishing import bp as publishing_bp
    app.register_blueprint(publishing_bp, url_prefix='/api/publishing')

    return app
