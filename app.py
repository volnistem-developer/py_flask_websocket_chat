from datetime import datetime
from flask import Flask, request, jsonify
from repository.database import db
from flask_socketio import SocketIO

from models.message import Message

#configurations
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SECRET_KEY"] = "CHAVE_SECRETA_WEBSOCKET"

db.init_app(app)
socketio = SocketIO(app)

#routes
@app.route('/message', methods=['POST'])
def create_message():
    data = request.get_json()

    if 'description' not in data:
        return jsonify({'message': 'Data value is invalid'}), 400

    description = data.get('description')
    created_at = datetime.now()

    message = Message(description=description, created_at=created_at)
    
    db.session.add(message)
    db.session.commit()

    return jsonify({'message': 'Message successfully created'})


#websocket connections
@socketio.on("connect")
def handle_connect():
    print("Client connected to the server")

@socketio.on("disconnect")
def handle_disconnect():
    print("Client has disconnected from the server")


#initialization
if __name__ == '__main__':
    socketio.run(app, debug=True)
