# models.py
from datetime import datetime, date
from extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

class Post(db.Model):
    __tablename__ = "posts"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    tag = db.Column(db.String(40))
    author = db.Column(db.String(120))
    # store as Date since main.py uses .date(); change to DateTime if needed
    published_at = db.Column(db.Date, default=lambda: datetime.utcnow().date(), index=True)
    content = db.Column(db.Text, nullable=False)
    code_snippets = db.Column(db.Text)           # <- used in main.py
    image_path = db.Column(db.String(255))
    video_path = db.Column(db.String(255))

    comments = db.relationship("Comment", backref="post", cascade="all, delete-orphan")

class Comment(db.Model):
    __tablename__ = "comments"
    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String(120))
    body = db.Column(db.Text, nullable=False)    # <- main.py expects .body
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id"), nullable=False)
