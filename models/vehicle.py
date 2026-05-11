from datetime import datetime
from .database import db


class Vehicle(db.Model):
    __tablename__ = 'vehicles'

    id = db.Column(db.Integer, primary_key=True)
    license_plate = db.Column(db.String(20), unique=True, nullable=False)
    brand = db.Column(db.String(64), nullable=False)
    model = db.Column(db.String(64), nullable=False)
    status = db.Column(db.String(32), nullable=False, default='In stock')
    location = db.Column(db.String(128), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    movements = db.relationship('Movement', backref='vehicle', cascade='all, delete-orphan', lazy=True)

    def __repr__(self):
        return f'<Vehicle {self.license_plate}>'
