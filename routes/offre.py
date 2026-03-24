from flask import Blueprint
from pymongo import MongoClient
from flask import jsonify, request

offre_bp = Blueprint('offre', __name__)


uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
offres = database.get_collection("offre")

@offre_bp.route('/ajoutoffre', methods=['POST'])
def ajoutoffre():
    try:
        data=request.get_json()
        newoffre={"description":data.get("description"),
                  "budget":data.get("budget"),
                  "delais":data.get("delais"),
                  "id_client":data.get("id_client"),
                  "statut":"enattente"}
        print(newoffre)
        result = offres.insert_one(newoffre)
        return jsonify({"message": "offre added"}), 201
    
    except Exception as e:
        return jsonify({"error":"error signing up", "details": str(e)}), 500