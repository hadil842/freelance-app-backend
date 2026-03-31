from flask import Blueprint
from flask_jwt_extended import get_jwt, jwt_required
from pymongo import MongoClient
from flask import jsonify, request

offre_bp = Blueprint('offre', __name__)


uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
offres = database.get_collection("offre")

@offre_bp.route('/ajoutoffre', methods=['POST'])
@jwt_required()
def ajoutoffre():
    try:
        data=request.get_json()
        
        claims = get_jwt()
        client_id = claims.get('id', 'user')
        
        newoffre={"description":data.get("description"),
                  "budget":int(data.get("budget")),
                  "delais":data.get("delais"),
                  "id_client":client_id,
                  "statut":"enattente"}

        result = offres.insert_one(newoffre)
        
        return jsonify({"message": "offre added"}), 201
    
    except Exception as e:
        print(str(e))
        return jsonify({"error":"error", "details": str(e)}), 500