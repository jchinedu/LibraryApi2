from flask import Blueprint, request, jsonify
from bson import ObjectId

from Schemas.book_schema import BookRequestSchema
from Services.author_service import get_author
from Services.book_service import book_to_response
from db import mongo


book_bp = Blueprint('book', __name__)
book_schema = BookRequestSchema()


@book_bp.route('/', methods=['POST'])
def create_book():
    data = request.get_json()
    errors = book_schema.validate(data)
    if errors:
        return jsonify(errors), 400
    result = mongo.db.books.insert_one(data)
    new_book = mongo.db.books.find_one({"_id": result.inserted_id})
    author = get_author(mongo, new_book.get("authorId"))
    return jsonify(book_to_response(new_book, author)), 201



@book_bp.route('', methods=['GET'])
def get_books():
    books = mongo.db.books.find()
    response = [
        book_to_response(b, get_author(mongo, b.get("authorId")))
        for b in books
    ]
    return jsonify(response), 200


@book_bp.route('/<id>', methods=['GET'])
def get_book_by_id(id):
    try:
        book = mongo.db.books.find_one({"_id": ObjectId(id)})
    except:
        return jsonify({"error": "Invalid ID format"}), 400

    if not book:
        return jsonify({"error": "Book not found"}), 404

    author = get_author(mongo, book.get("authorId"))
    return jsonify(book_to_response(book, author)), 200
