def to_author_dto(author):
    if not author:
        return None
    return {
        "id": str(author["_id"]),
        "name": author["name"],
        "bio": author.get("bio")
    }

def to_book_dto(book, author=None):
    if not book:
        return None
    return {
        "id": str(book["_id"]),
        "title": book["title"],
        "genre": book.get("genre"),
        "yearPublished": book.get("yearPublished"),
        "author": to_author_dto(author) if author else None
    }
