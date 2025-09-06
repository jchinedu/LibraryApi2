from marshmallow import Schema, fields

class BookRequestSchema(Schema):
    title = fields.String(required=True)
    authorId = fields.String(required=True)
    genre = fields.String()
    yearPublished = fields.Integer(required=True)
