import os
from flask import Flask
from extensions import db, login_manager
from models import User
from main import main_bp
from auth import auth_bp
from flask_migrate import Migrate

def create_app():
    app = Flask(__name__, template_folder="templates", static_folder="static")

    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev-secret-key"),
        # Use env var or hardcode during local dev:
        SQLALCHEMY_DATABASE_URI=os.environ.get(
            "DATABASE_URL",
            "mysql+pymysql://root:Root%40%403131@localhost/myNewBlog"
        ),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        UPLOAD_FOLDER=os.path.join("static", "uploads"),
        MAX_CONTENT_LENGTH=32 * 1024 * 1024,
    )

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    Migrate(app, db)  # enables `flask db` commands

    @login_manager.user_loader
    def load_user(user_id: str):
        return User.query.get(int(user_id))

    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "error"

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
