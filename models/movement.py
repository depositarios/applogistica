from datetime import datetime
from .database import db


class Movement(db.Model):
    __tablename__ = 'movements'

    id = db.Column(db.Integer, primary_key=True)
    vehicle_id = db.Column(db.Integer, db.ForeignKey('vehicles.id'), nullable=False)
    type = db.Column(db.String(10), nullable=False)
    date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    notes = db.Column(db.Text)
    location = db.Column(db.String(128), nullable=False)

    def __repr__(self):
        return f"<Movement {self.type} {self.date.strftime('%Y-%m-%d')}>"
