from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from app import app, db
from models.venue import Venue

@app.route('/venues', methods=['POST'])
@jwt_required()
def create_venue():
    token_data = get_jwt()
    user_role = token_data.get('role')
    
    if user_role != 'organizer':
        return jsonify({"error": "Only organizers can create venues"}), 403
        
    data = request.get_json()
    
    new_venue = Venue(
        name=data.get('name'),
        address=data.get('address'),
        city=data.get('city')
    )
    
    db.session.add(new_venue)
    db.session.commit()
    
    return jsonify(new_venue.to_dict()), 201

@app.route('/venues', methods=['GET'])
def list_venues():
    venues = Venue.query.all()
    venue_list = [venue.to_dict() for venue in venues]
    return jsonify(venue_list), 200
