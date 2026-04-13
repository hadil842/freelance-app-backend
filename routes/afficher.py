from bson import ObjectId
from flask import Blueprint
from flask_jwt_extended import get_jwt, jwt_required
from pymongo import MongoClient
from flask import jsonify, request

afficher_bp = Blueprint('afficher', __name__)


uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
services= database.get_collection("service")

@afficher_bp.route('/services',methods=['GET'])
#@jwt_required()
def afficherservices():
    try:
        liste=list(services.find())
        for s in liste:
            s['_id']=str(s['_id'])
        return jsonify(liste), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
@afficher_bp.route('/services/<id>',methods=['GET'])
@jwt_required()
def get_service(id):
    try:
        service = services.find_one({"_id": ObjectId(id)})
        if not service:
            return jsonify({"error": "Service introuvable"}), 404
        service["_id"] = str(service["_id"])
        return jsonify(service), 200
    except:
        return jsonify({"error": "Erreur serveur"}), 500


