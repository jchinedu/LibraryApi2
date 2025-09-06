def book_to_response(book, author=None):
    if not book:
        return None
    return {
        "id": str(book["_id"]),
        "title": book["title"],
        "genre": book.get("genre"),
        "yearPublished": book.get("yearPublished"),
        "author": {
            "id": str(author["_id"]),
            "name": author["name"],
            "bio": author.get("bio")
        } if author else None
    }
