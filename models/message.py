from repository.database import db

class Message(db.Model):
    id = db.Column(db.Integer(), primary_key=True)
    description = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False)