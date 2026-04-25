from bson import ObjectId
from flask_jwt_extended import get_jwt, jwt_required
from pymongo import MongoClient
from flask import Blueprint, jsonify, request

stas_bp = Blueprint('statistiques', __name__)

uri = "mongodb://localhost:27017/"
client = MongoClient(uri)  
database = client.get_database("mydb")
services= database.get_collection("service")
offres= database.get_collection("offre")
clients= database.get_collection("client")
freelancers= database.get_collection("freelancer")

@stas_bp.route("/stas",methods=['GET'])
def statistiques():
    
    nbrcl=clients.estimated_document_count()
    nbrfr=freelancers.estimated_document_count()
    nbrser=services.estimated_document_count()
    nbrofr=offres.estimated_document_count()
    
    return jsonify({"nbrcli":nbrcl,"nbrfr":nbrfr,"nbrser":nbrser,"nbrofr":nbrofr})
