import os
from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required
from werkzeug.utils import secure_filename
from extensions import db
from models import Post, Comment
from sqlalchemy.orm import selectinload

main_bp = Blueprint("main", __name__, template_folder="templates")

ALLOWED_IMAGE = {"png","jpg","jpeg","gif","webp"}
ALLOWED_VIDEO = {"mp4","webm","ogg"}

def _allowed(filename, allowed):
    return "." in filename and filename.rsplit(".",1)[1].lower() in allowed

@main_bp.get("/")
@login_required
def home():
    posts = Post.query.order_by(Post.id.desc()).all()
    return render_template("home.html", posts=posts)


@main_bp.post("/posts")
@login_required
def create_post():
    title = request.form.get("title","").strip()
    author = request.form.get("author","").strip()
    date_str = request.form.get("published_at","").strip()
    tag = request.form.get("tag","").strip()
    content = request.form.get("content","").strip()
    code = request.form.get("code_snippets","").strip()

    if not (title and author and content):
        flash("Title, Author, and Content are required.","error")
        return redirect(url_for("main.home"))

    published_at = datetime.strptime(date_str,"%Y-%m-%d").date() if date_str else datetime.utcnow().date()

    image_path = None
    video_path = None

    if "image" in request.files:
        img = request.files["image"]
        if img and img.filename:
            if _allowed(img.filename, ALLOWED_IMAGE):
                fname = secure_filename(img.filename)
                img.save(os.path.join(current_app.config["UPLOAD_FOLDER"], fname))
                image_path = f"uploads/{fname}"
            else:
                flash("Invalid image type.","error")
    if "video" in request.files:
        vid = request.files["video"]
        if vid and vid.filename:
            if _allowed(vid.filename, ALLOWED_VIDEO):
                fname = secure_filename(vid.filename)
                vid.save(os.path.join(current_app.config["UPLOAD_FOLDER"], fname))
                video_path = f"uploads/{fname}"
            else:
                flash("Invalid video type.","error")

    post = Post(
        title=title, author=author, published_at=published_at,
        content=content, tag=tag, image_path=image_path, video_path=video_path,
        code_snippets=code
    )
    db.session.add(post)
    db.session.commit()
    flash("Post published.","success")
    return redirect(url_for("main.home"))

@main_bp.post("/posts/<int:post_id>/comments")
@login_required
def add_comment(post_id: int):
    author = request.form.get("comment_author","").strip() or "Anonymous"
    body = request.form.get("comment_body","").strip()
    if not body:
        flash("Comment cannot be empty.","error")
        return redirect(url_for("main.home") + f"#post-{post_id}")
    if not Post.query.get(post_id):
        flash("Post not found.","error")
        return redirect(url_for("main.home"))
    c = Comment(post_id=post_id, author=author, body=body)
    db.session.add(c)
    db.session.commit()
    flash("Comment added.","success")
    return redirect(url_for("main.home") + f"#post-{post_id}")

@main_bp.post("/posts/<int:post_id>/delete")
@login_required
def delete_post(post_id: int):
    post = Post.query.get_or_404(post_id)
    try:
        db.session.delete(post)
        db.session.commit()
        flash("Post deleted.","success")
    except Exception:
        db.session.rollback()
        flash("Could not delete post.","error")
    return redirect(url_for("main.home"))

@main_bp.get("/home")
@login_required
def home_readonly():
    posts = Post.query.order_by(Post.id.desc()).all()
    return render_template("home_readonly.html", posts=posts)

@main_bp.get("/about")
@login_required
def about():
    return render_template("about.html")


@main_bp.get("/contact")
@login_required
def contact():
    return render_template("contact.html")
