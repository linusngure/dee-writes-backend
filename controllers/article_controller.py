from flask import Blueprint, request, jsonify
from database import load_json, save_json
from models import Article
import os

article_bp = Blueprint("article", __name__, url_prefix="/api/articles")

ARTICLES_FILE = "articles.js"

@article_bp.route("/", methods=["GET"])
def get_articles():
    articles = load_json(ARTICLES_FILE)
    return jsonify(articles)

@article_bp.route("/", methods=["POST"])
def add_article():
    data = request.form
    files = request.files

    image_file = files.get("image")
    image_filename = None

    if image_file:
        image_filename = image_file.filename
        image_path = os.path.join("static/uploads", image_filename)
        image_file.save(image_path)

    article = Article(
        title=data.get("title"),
        content=data.get("content"),
        author=data.get("author"),
        image=image_filename
    )

    articles = load_json(ARTICLES_FILE)
    articles.append(article.to_dict())
    save_json(ARTICLES_FILE, articles)

    return jsonify({"message": "Article added successfully!"})
@article_bp.route("/<int:article_id>", methods=["DELETE"])
def delete_article(article_id):
    articles = load_json(ARTICLES_FILE)
    article = next((a for a in articles if a.get("id") == article_id), None)

    if not article:
        return {"error": "Article not found"}, 404

    # Remove article image if exists
    if article.get("image"):
        image_path = os.path.join("static/uploads", article["image"])
        if os.path.exists(image_path):
            os.remove(image_path)

    # Remove article from list and save
    articles = [a for a in articles if a.get("id") != article_id]
    save_json(ARTICLES_FILE, articles)

    return {"message": "Article deleted successfully!"}
@article_bp.route("/<int:article_id>", methods=["PUT"])
def update_article(article_id):
    articles = load_json(ARTICLES_FILE)
    article = next((a for a in articles if int(a.get("id")) == article_id), None)

    if not article:
        return {"error": "Article not found"}, 404

    data = request.form
    files = request.files

    # Update title/content
    article["title"] = data.get("title", article["title"])
    article["content"] = data.get("content", article["content"])

    # Update image if a new one is uploaded
    image_file = files.get("image")
    if image_file:
        # Remove old image
        if article.get("image"):
            old_path = os.path.join("static/uploads", article["image"])
            if os.path.exists(old_path):
                os.remove(old_path)
        # Save new image
        image_filename = image_file.filename
        image_path = os.path.join("static/uploads", image_filename)
        image_file.save(image_path)
        article["image"] = image_filename

    # Save updated articles
    save_json(ARTICLES_FILE, articles)

    return {"message": "Article updated successfully!", "article": article}
COMMENTS_FILE = "backend/comments.json"
@article_bp.route("/<int:article_id>/comments", methods=["GET"])
def get_comments(article_id):
    comments = load_json(COMMENTS_FILE)
    article_comments = [c for c in comments if int(c.get("article_id")) == article_id]
    return {"comments": article_comments}
@article_bp.route("/<int:article_id>/comments", methods=["POST"])
def add_comment(article_id):
    data = request.json
    name = data.get("name")
    message = data.get("message")

    if not name or not message:
        return {"error": "Name and message are required"}, 400

    comments = load_json(COMMENTS_FILE)
    new_comment = {
        "id": len(comments) + 1,
        "article_id": article_id,
        "name": name,
        "message": message
    }
    comments.append(new_comment)
    save_json(COMMENTS_FILE, comments)

    return {"message": "Comment added successfully!", "comment": new_comment}
