from marshmallow import Schema, fields

class AuthorRequestSchema(Schema):
    name = fields.String(required=True)
    bio = fields.String()
