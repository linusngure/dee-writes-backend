from flask import Flask
from flask_cors import CORS

from config import Config
from controllers.auth_controller import auth_bp
from controllers.article_controller import article_bp
import os

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# Ensure upload folder exists
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(article_bp)

@app.route("/")
def home():
    return "Backend is running!"

if __name__ == "__main__":
    app.run(debug=True)
