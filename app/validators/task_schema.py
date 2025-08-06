from marshmallow import Schema, fields

class TaskSchema(Schema):
    title = fields.String(required=True)
    description = fields.String(required=False)
    status = fields.String(required=False)
    assigned_to = fields.String(required=False)
    due_date = fields.Date(required=False)
