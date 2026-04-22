from bson import ObjectId
from flask_jwt_extended import get_jwt, jwt_required
from pymongo import MongoClient
from flask import Blueprint, jsonify, request

rejeter_bp = Blueprint('rejeter', __name__)

uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
services= database.get_collection("service")
offres= database.get_collection("offre")

@rejeter_bp.route("/offre",methods=['POST'])
@jwt_required()
def rejeter_offre():
    try:
        data = request.get_json()
        id = data.get("id")
        
        resultat = offres.update_one(
                {"_id": ObjectId(id)},
               {"$set": {  
                  "statut": "rejete"
         }})
        return jsonify(resultat.matched_count)
    except Exception as e:
        print(str(e))
        return jsonify({"error":str(e)}),500             

@rejeter_bp.route("/service",methods=['POST'])
@jwt_required()
def rejeter_service():
    try:
        data = request.get_json()
        id = data.get("id")
        
        resultat = services.update_one(
                {"_id": ObjectId(id)},
               {"$set": {  
                  "statut": "rejete"
         }})
        return jsonify(resultat.matched_count)
    except Exception as e:
        print(str(e))
        return jsonify({"error":str(e)}),500  