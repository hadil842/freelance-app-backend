from bson import ObjectId
from flask import Blueprint
from flask_jwt_extended import get_jwt, jwt_required
from pymongo import MongoClient
from flask import jsonify, request

userdata_bp=Blueprint('userdata',__name__)

uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
clients = database.get_collection("client")
freelancers=database.get_collection("freelancer")

@userdata_bp.route('/client',methods=['POST'])
@jwt_required()
def get_datacli():
    try:
        claims = get_jwt()
        client_id =str(claims.get('id', 'user'))
        
        client={"_id":ObjectId(client_id)}
        
        result=clients.find_one(client)
        
        if result is None:
            return jsonify({"message": "user not found"}), 404
        
        return jsonify({"nom":result['nom'],"prenom":result['prenom']
                ,"profession":result['profession'],"email":result['email']}),200
        
    except Exception as e:
        print(str(e))
        return jsonify({"error":str(e)}),500


@userdata_bp.route('/freelancer',methods=['POST'])
@jwt_required()
def get_datafree():
    try:
      claims = get_jwt()
      free_id =str(claims.get('id', 'user'))
        
      freel={"_id":ObjectId(free_id)}
        
      result=freelancers.find_one(freel)
        
      if result is None:
            return jsonify({"message": "user not found"}), 404
        
      return jsonify({"nom":result['nom'],"prenom":result['prenom']
                ,"profession":result['profession'],"email":result['email'],
               "bio":result['bio'],"competances":result['competances'],"cv":result['cv'],"portfolio":result['portfolio']}),200
        
    except Exception as e:
        print(str(e))
        return jsonify({"error":str(e)}),500


        