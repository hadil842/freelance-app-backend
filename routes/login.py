from flask import jsonify, request
from flask_jwt_extended import create_access_token
from pymongo import MongoClient
from werkzeug.security import check_password_hash
from flask import Blueprint

login_bp = Blueprint('login', __name__)



uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
users = database.get_collection("client")
freelancer= database.get_collection("freelancer")
admin= database.get_collection("admin")

@login_bp.route('/loginclient', methods=['POST'])
def loginclient():
    try:
        data = request.get_json()
        user = {"prenom": data.get("prenom")}
        
        result = users.find_one(user)
    
        if result is None:
            return jsonify({"message": "user not found"}), 404
        
        if check_password_hash(result.get("password"),data.get("password")):
            access_token = create_access_token(
            identity=data.get("prenom"),
            additional_claims={'id': str(result['_id'])}
             )
            return jsonify({'jwt':access_token}), 200
        else:
            return jsonify({"message": "invalid password"}), 401

    except Exception as e:
        print(str(e))
        return jsonify({'error':str(e)}), 500
    
@login_bp.route('/loginfreel', methods=['POST'])
def loginfreel():
    try:
        data = request.get_json()
        freel = {"prenom": data.get("prenom")}
        
        
        result = freelancer.find_one(freel)
        
        if result is None:
            return jsonify({"message": "freelancer not found"}), 404
        
        if check_password_hash(result.get("password"),data.get("password")):
            access_token = create_access_token(
               identity=data.get("prenom"),
               additional_claims={'id': str(result['_id'])}
             )
            return jsonify({'jwt':access_token}), 200
        else:
            return jsonify({"message": "Invalid Password"}), 401

    except Exception as e:
        print(str(e))
        return jsonify({'error':str(e)}), 500


@login_bp.route('/loginadmin', methods=['POST'])
def loginadmin():
    try:
        data = request.get_json()
        ad = {"prenom": data.get("prenom")}
        result = admin.find_one(ad)
        
        if result is None:
            return jsonify({"message": "admin not found"}), 404
        
        if check_password_hash(result.get("password"),data.get("password")):
            access_token = create_access_token(
               identity=data.get("prenom"),
               additional_claims={'id': str(result['_id'])}
             )
            return jsonify({'jwt':access_token}), 200
        else:
            return jsonify({"message": "invalid password"}), 401

    except Exception as e:
        print(str(e))
        return jsonify({'error':str(e)}), 500