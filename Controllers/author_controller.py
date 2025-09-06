from bson import ObjectId
from bson.errors import InvalidId
from flask import Blueprint, request, jsonify

from App import mongo
from Schemas import author_schema
from Schemas.author_schema import AuthorRequestSchema
from Services.author_service import author_to_response

author_bp = Blueprint("authors", __name__)
author_schema = AuthorRequestSchema()


@author_bp.route("", methods=["POST"])
def create_author():
    data = request.get_json()
    errors = author_schema.validate(data)
    if errors:
        return jsonify(errors), 400
    result = mongo.db.authors.insert_one(data)
    new_author = mongo.db.authors.find_one({"_id": result.inserted_id})
    return jsonify(author_to_response(new_author)), 201

@author_bp.route("", methods=["GET"])
def get_all_authors():
    authors = mongo.db.authors.find()
    return jsonify([author_to_response(a) for a in authors])

@author_bp.route("", methods=["GET"])
def get_author_by_id():
    try:
        author = mongo.db.authors.find_one({"_id": ObjectId(id)})
    except:
        return jsonify({"error": "Not Found"}), 404
    if not author:
        return jsonify({"error": "Not found"}), 404
    return jsonify(author_to_response(author))

@author_bp.route("", methods=["DELETE"])
def delete_author():
    author = mongo.db.authors.find_one({"_id": ObjectId(id)})
    if not author:
        return jsonify({"error": "Not found"}), 404
    mongo.db.authors.delete_one({"_id": ObjectId(id)})
    return {"message": "Deleted successfully"}, 200

