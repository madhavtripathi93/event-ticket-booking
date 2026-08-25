from flask import request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app import app, db
from models.user import User

@app.route('/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    email = data.get('email').lower()
    password = data.get('password')
    name = data.get('name')
    role = data.get('role', 'user')
    
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({"error": "Email already exists"}), 409
        
    if role not in ['user', 'organizer']:
        role = 'user'
        
    hashed_password = generate_password_hash(password)
        
    new_user = User(
        name=name,
        email=email,
        password_hash=hashed_password,
        role=role
    )
    
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify(new_user.to_dict()), 201

@app.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email').lower()
    password = data.get('password')
    
    user = User.query.filter_by(email=email).first()
    
    if not user:
        return jsonify({"error": "Invalid email"}), 401
        
    if not check_password_hash(user.password_hash, password):
        return jsonify({"error": "Invalid password"}), 401
        
    access_token = create_access_token(
        identity=str(user.id), 
        additional_claims={"role": user.role}
    )
    
    return jsonify(access_token=access_token)

@app.route('/auth/me', methods=['GET'])
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    return jsonify(user.to_dict())
