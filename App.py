from flask import Flask
from flask_pymongo import PyMongo
from db import mongo
def create_app():
    app = Flask(__name__)

    app.config["MONGO_URI"] = "mongodb://localhost:27017/mars_app"
    mongo.init_app(app)

    from Controllers.author_controller import author_bp
    from Controllers.book_controller import book_bp


    app.register_blueprint(author_bp, url_prefix="/authors")
    app.register_blueprint(book_bp, url_prefix="/books")
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)



