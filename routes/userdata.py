from bson import ObjectId
from flask import Blueprint
from flask_jwt_extended import get_jwt, jwt_required
from pymongo import MongoClient
from flask import jsonify, request
from werkzeug.security import check_password_hash

userdata_bp=Blueprint('userdata',__name__)

uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
clients = database.get_collection("client")
freelancers=database.get_collection("freelancer")
administrateurs=database.get_collection("admin")

@userdata_bp.route('/client',methods=['POST'])
@jwt_required()
def get_datacli():
    try:
        claims = get_jwt()
        client_id =str(claims.get('id', 'user'))
        
        client={"_id":ObjectId(client_id)}
        
        result=clients.find_one(client)
        
        if result is None:
            return jsonify({"message": "User not Found"}), 404
        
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
            return jsonify({"message": "User not Found"}), 404
        
      return jsonify({"nom":result['nom'],"prenom":result['prenom']
                ,"profession":result['profession'],"email":result['email'],
               "bio":result['bio'],"competances":result['competances'],"cv":result['cv'],"portfolio":result['portfolio']}),200
        
    except Exception as e:
        print(str(e))
        return jsonify({"error":str(e)}),500
    
    
@userdata_bp.route('/modifreelancer',methods=['POST'])
@jwt_required()
def get_modiffree():
    try:
        
      data = request.get_json()
      claims = get_jwt()
      free_id =str(claims.get('id', 'user'))
      print(claims)
        
      query = { "_id": ObjectId(free_id)}
      result=freelancers.find_one(query)
      
      if check_password_hash(result.get("password"),data.get("password")) :
        new_values = { "$set": {"profession": data.get("profession"),
            "bio":data.get("bio"),
            "competances":data.get("competances"),
            "cv":data.get("cv"),
            "portfolio":data.get("portfolio")}}
        freelancers.update_one(query, new_values)  
        return jsonify({"message":"Succes"}),200
      else:
          return jsonify({"message":"Password Invalid"}),401
    except Exception as e:
        print(str(e))
        return jsonify({"error":str(e)}),500


@userdata_bp.route('/admin',methods=['POST'])
@jwt_required()
def get_datadmin():
    try:
      claims = get_jwt()
      admin_id =str(claims.get('id', 'user'))
        
      admin={"_id":ObjectId(admin_id)}
        
      result=administrateurs.find_one(admin)
        
      if result is None:
            return jsonify({"message": "User not Found"}), 404
        
      return jsonify({"nom":result['nom'],"prenom":result['prenom']
                ,"email":result['email']}),200
    except Exception as e:
        print(str(e))
        return jsonify({"error":str(e)}),500
      