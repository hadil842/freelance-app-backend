from flask import jsonify, request
from pymongo import MongoClient
from werkzeug.security import generate_password_hash
from flask import Blueprint


signup_bp = Blueprint('signup', __name__)

uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
users = database.get_collection("client")
freelancer= database.get_collection("freelancer")

@signup_bp.route('/signclient', methods=['POST'])
def creationcompteclient():
    try:
        data = request.get_json()
        newuser = {
            "nom": data.get("nom"),
            "prenom": data.get("prenom"),
            "email": data.get("email"),
            "password": generate_password_hash(data.get("password")),
            "profession": data.get("profession"),
            "statut": "encours"
        }
        
        result = users.insert_one(newuser)
        return jsonify({"message": "user added"}), 201
        
    except Exception as e:
        return jsonify({"error":"error signing up", "details": str(e)}), 500

@signup_bp.route('/signfreelancer', methods=['POST'])
def creationcomptefreelancer():
    try:
        data = request.get_json()
        
        newfree = {
            "nom": data.get("nom"),
            "prenom": data.get("prenom"),
            "email": data.get("email"),
            "password": generate_password_hash(data.get("password")),
            "profession": data.get("profession"),
            "statut": "encours",
            "bio":data.get("bio"),
            "competances":data.get("competances"),
            "cv":data.get("cv"),
            "portfolio":data.get("portfolio")
        }
        
        result = freelancer.insert_one(newfree)
        return jsonify({"message": "freelancer added"}), 201
        
    except Exception as e:
        return jsonify({"error":"error signing up", "details": str(e)}), 500
    
