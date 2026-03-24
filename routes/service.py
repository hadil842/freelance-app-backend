from flask import Blueprint, jsonify, request
from pymongo import MongoClient



service_bp = Blueprint('service', __name__)

uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
services= database.get_collection("service")

@service_bp.route('/ajoutservice', methods=['POST'])
def ajoutservice():
    try:
        data=request.get_json()
        newservice={"titre":data.get("titre"),
                  "prix":data.get("prix"),
                  "tags":data.get("tags"),
                  "description":data.get("description"),
                  "id_fre":data.get("id_fre"),
                  "statut":"enattente",
                  "statutachat":"nonachete"}
        result = services.insert_one(newservice)
        return jsonify({"message": "service added"}), 201
    
    except Exception as e:
        return jsonify({"error":"error", "details": str(e)}), 500