from flask import Blueprint
from flask_jwt_extended import get_jwt, jwt_required
from pymongo import MongoClient
from flask import jsonify, request

ajout_bp = Blueprint('ajout', __name__)


uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
offres = database.get_collection("offre")
services= database.get_collection("service")
propositions=database.get_collection("proposition")

@ajout_bp.route('/ajoutoffre', methods=['POST'])
@jwt_required()
def ajoutoffre():
    try:
        data=request.get_json()
        
        claims = get_jwt()
        client_id = claims.get('id', 'user')
        
        newoffre={"description":data.get("description"),
                  "budget":int(data.get("budget")),
                  "delais":data.get("delais"),
                  "titre":data.get("titre"),
                  "tags":data.get("tags"),
                  "id_client":client_id,
                  "statut":"enattente"}

        result = offres.insert_one(newoffre)
        
        return jsonify({"message": "offre added"}), 201
    
    except Exception as e:
        print(str(e))
        return jsonify({"error":"error", "details": str(e)}), 500
    
@ajout_bp.route('/ajoutservice', methods=['POST'])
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
    

#ajout proposition

@ajout_bp.route('/ajoutproposition', methods=['POST'])
@jwt_required()
def ajoutproposition():
    try:
        data=request.get_json()
        claims = get_jwt()
        free_id = claims.get('id', 'user')
        id_offre=data.get("id_offre")
        newproposition={"description":data.get("description"),
                  "id_offre":id_offre,
                  "id_free":free_id}
        result = propositions.insert_one(newproposition)
        return jsonify({"message": "proposition added"}), 201
    
    except Exception as e:
        return jsonify({"error":"error", "details": str(e)}), 500