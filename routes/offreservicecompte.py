from bson import ObjectId
from flask import Blueprint
from flask_jwt_extended import get_jwt, jwt_required
from pymongo import MongoClient
from flask import jsonify, request

offreservcompte_bp = Blueprint('offreservicecompte', __name__)


uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
services= database.get_collection("service")
offres= database.get_collection("offre")

@offreservcompte_bp.route('/offre',methods=['POST'])
@jwt_required()
def offre():
    try:
      claims = get_jwt()
      cli_id =str(claims.get('id', 'user'))
    
      offre={"id_client":str(cli_id)}
      
      result=list(offres.find(offre))
      for s in result:
            s['_id']=str(s['_id'])
      
      return  jsonify(result),200
  
    except Exception as e:
        print(str(e))
        return jsonify({"error":str(e)}),500
    
@offreservcompte_bp.route('/service',methods=['POST'])
@jwt_required()
def service():
    try:
      claims = get_jwt()
      free_id =str(claims.get('id', 'user'))
    
      service={"id_fre":str(free_id)}
      
      result=list(services.find(service))
      for s in result:
            s['_id']=str(s['_id'])
      
      return jsonify(result),200
  
  
    except Exception as e:
        print(str(e))
        return jsonify({"error":str(e)}),500
        