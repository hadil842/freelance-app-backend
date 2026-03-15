from flask import Flask, jsonify, request
from flask_cors import CORS, cross_origin
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
from flask import Blueprint


signin_bp = Blueprint('signin', __name__)

uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
users = database.get_collection("client")
freelancer= database.get_collection("freelancer")

@signin_bp.route('/signclient', methods=['POST'])
def creationcompteclient():
    try:
        data = request.get_json()
        newuser = {
            "nom": data.get("nom"),
            "prenom": data.get("prenom"),
            "email": data.get("email"),
            "password": generate_password_hash(data.get("password")),
            "profession": data.get("profession"),
            "status": "encours"
        }
        
        result = users.insert_one(newuser)
        return jsonify({"message": "user added"}), 201
        
    except Exception as e:
        print(f"DEBUG ERROR: {e}")
        return jsonify({"error":"error signing up", "details": str(e)}), 500

@signin_bp.route('/signfreelancer', methods=['POST'])
def creationcomptefreelancer():
    try:
        data = request.get_json()
        newfree = {
            "nom": data.get("nom"),
            "prenom": data.get("prenom"),
            "email": data.get("email"),
            "password": generate_password_hash(data.get("password")),
            "profession": data.get("profession"),
            "status": "encours",
            "bio":data.get("bio"),
            "competances":data.get("competances"),
            "cv":data.get("cv"),
            "portfolio":data.get("portfolio")
        }
        
        result = freelancer.insert_one(newfree)
        return jsonify({"message": "freelancer added"}), 201
        
    except Exception as e:
        return jsonify({"error":"error signing up", "details": str(e)}), 500
    
