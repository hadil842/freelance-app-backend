from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt, jwt_required
from pymongo import MongoClient



service_bp = Blueprint('service', __name__)

uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
services= database.get_collection("service")

@service_bp.route('/ajoutservice', methods=['POST'])
@jwt_required()
def ajoutservice():
    try:
        data=request.get_json()
        claims = get_jwt()
        freel_id = claims.get('id', 'user')
        newservice={"titre":data.get("titre"),
                  "prix":int(data.get("prix")),
                  "tags":data.get("tags"),
                  "description":data.get("description"),
                  "id_fre":freel_id,
                  "statut":"enattente",
                  "statutachat":"nonachete"}
        result = services.insert_one(newservice)
        return jsonify({"message": "service added"}), 201
    
    except Exception as e:
        return jsonify({"error":"error", "details": str(e)}), 500