from bson.objectid import ObjectId


def get_author(mongo, author_id):
    if not author_id:
        return None
    return mongo.db.authors.find_one({"_id": ObjectId(author_id)})

def author_to_response(author):
    if not author:
        return None
    return {
        "id": str(author["_id"]),
        "name": author["name"],
        "bio": author.get("bio")
    }
