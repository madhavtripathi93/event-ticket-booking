from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from app import app, db
from models.event import Event
from models.seat import Seat
from datetime import datetime

@app.route('/events', methods=['POST'])
@jwt_required()
def create_event():
    token_data = get_jwt()
    if token_data.get('role') != 'organizer':
        return jsonify({"error": "Only organizers can create events"}), 403
        
    current_user_id = get_jwt_identity()
    data = request.get_json()
    
    starts_at = datetime.fromisoformat(data['starts_at'])
    ends_at = datetime.fromisoformat(data['ends_at'])
    
    new_event = Event(
        title=data.get('title'),
        description=data.get('description'),
        category=data.get('category'),
        venue_id=data.get('venue_id'),
        organizer_id=current_user_id,
        starts_at=starts_at,
        ends_at=ends_at
    )
    
    db.session.add(new_event)
    db.session.commit()
    
    return jsonify(new_event.to_dict()), 201

@app.route('/events', methods=['GET'])
def list_events():
    events = Event.query.all()
    return jsonify([event.to_dict() for event in events]), 200

@app.route('/events/<int:event_id>/seats', methods=['POST'])
@jwt_required()
def add_seats(event_id):
    token_data = get_jwt()
    if token_data.get('role') != 'organizer':
        return jsonify({"error": "Only organizers can add seats"}), 403
        
    event = Event.query.get(event_id)
    if not event:
        return jsonify({"error": "Event not found"}), 404
        
    current_user_id = get_jwt_identity()
    if str(event.organizer_id) != current_user_id:
        return jsonify({"error": "You do not own this event"}), 403
        
    data = request.get_json()
    seats_list = data.get('seats', [])
    
    created_seats = []
    for seat_info in seats_list:
        new_seat = Seat(
            event_id=event.id,
            seat_number=seat_info.get('seat_number'),
            price=seat_info.get('price')
        )
        db.session.add(new_seat)
        created_seats.append(new_seat)
        
    db.session.commit()
    
    return jsonify([seat.to_dict() for seat in created_seats]), 201
