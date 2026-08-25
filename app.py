from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

# Database config - default to postgres for local docker-compose
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/event_booking')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# JWT config
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'super-secret-key')

# Initialize extensions globally
db = SQLAlchemy(app)
jwt = JWTManager(app)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

# Import models so SQLAlchemy knows about them (must be imported after db is created)
from models.user import User
from models.venue import Venue
from models.event import Event
from models.seat import Seat
from models.booking import Booking, BookingItem

with app.app_context():
    db.create_all()

# Import controllers (must be imported after app is created to register routes)
import controllers.auth
import controllers.venues
import controllers.events
import controllers.bookings

if __name__ == '__main__':
    app.run(debug=True, port=8000)