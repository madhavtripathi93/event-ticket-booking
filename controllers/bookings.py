from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import app, db
from models.booking import Booking, BookingItem
from models.seat import Seat
import uuid

@app.route('/events/<int:event_id>/bookings', methods=['POST'])
@jwt_required()
def create_booking(event_id):
    user_id = get_jwt_identity()
    data = request.get_json()
    seat_ids = data.get('seat_ids', [])
    
    if not seat_ids:
        return jsonify({"error": "No seats provided"}), 400
        
    # use with_for_update to lock rows and prevent double booking
    seats = Seat.query.filter(Seat.id.in_(seat_ids), Seat.event_id == event_id).with_for_update().all()
    
    if len(seats) != len(seat_ids):
        db.session.rollback()
        return jsonify({"error": "One or more seats not found for this event"}), 404
        
    for seat in seats:
        if seat.status != 'AVAILABLE':
            db.session.rollback()
            return jsonify({"error": f"Seat {seat.seat_number} is already booked"}), 409
            
    total_amount = sum(seat.price for seat in seats)
    
    random_id = uuid.uuid4().hex[:10].upper()
    ticket_reference = f"TKT-{random_id}"
    
    new_booking = Booking(
        reference=ticket_reference,
        user_id=user_id,
        event_id=event_id,
        total_amount=total_amount
    )
    db.session.add(new_booking)
    db.session.flush() 
    
    for seat in seats:
        seat.status = 'BOOKED'
        booking_item = BookingItem(
            booking_id=new_booking.id,
            seat_id=seat.id,
            unit_price=seat.price
        )
        db.session.add(booking_item)
        
    db.session.commit()
    
    return jsonify(new_booking.to_dict()), 201

@app.route('/bookings/me', methods=['GET'])
@jwt_required()
def my_bookings():
    user_id = get_jwt_identity()
    bookings = Booking.query.filter_by(user_id=user_id).all()
    return jsonify([booking.to_dict() for booking in bookings]), 200
