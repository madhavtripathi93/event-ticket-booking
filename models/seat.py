from app import db

class Seat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), nullable=False)
    seat_number = db.Column(db.String(30), nullable=False)
    price = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='AVAILABLE')

    def to_dict(self):
        return {
            'id': self.id,
            'event_id': self.event_id,
            'seat_number': self.seat_number,
            'price': self.price,
            'status': self.status
        }