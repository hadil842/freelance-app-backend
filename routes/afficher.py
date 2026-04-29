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
clients=database.get_collection("client")
freelancers=database.get_collection("freelancer")
offres=database.get_collection("offre")
propositions=database.get_collection("proposition")
#service
@afficher_bp.route('/services',methods=['GET'])
def afficherservicestout():
    try:
        liste=list(services.find())
        for s in liste:
            s['_id']=str(s['_id'])
        return jsonify(liste), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@afficher_bp.route('/services/categorie/<string:tags>',methods=['GET'])
def afficherservices(tags):
    try:
        liste=list(services.find({'tags':tags.lower(),'statut':"accepte"}))

        for s in liste:
            s['_id']=str(s['_id'])
            freelancer=freelancers.find_one({"_id":ObjectId(s['id_fre'])})
            if freelancer:
                s['nom_free']=freelancer.get('nom','')
                s['prenom_free']=freelancer.get('prenom','')
            else:
                s['nom_free']='Inconnu'
                s['prenom_free']=''

        return jsonify(liste), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@afficher_bp.route('/services/<id>',methods=['GET'])
def get_service(id):
    try:
        service = services.find_one({"_id": ObjectId(id)})
        if not service:
            return jsonify({"error": "Service introuvable"}), 404
        service['_id'] = str(service['_id'])
        return jsonify(service), 200
    except:
        return jsonify({"error": "Erreur serveur"}), 500


#offres
@afficher_bp.route('/offres',methods=['GET'])
def afficheroffrestout():
    try:
        liste=list(offres.find())
        for s in liste:
            s['_id']=str(s['_id'])
        return jsonify(liste), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500  
    

@afficher_bp.route('/offres/categorie/<string:tags>',methods=['GET'])
def afficheroffres(tags):
    try:
        liste=list(offres.find({'tags':tags.lower(),'statut':"accepte"}))

        for s in liste:
            s['_id']=str(s['_id'])
            client=clients.find_one({"_id":ObjectId(s['id_cli'])})
            if client:
                s['nom_cli']=client.get('nom','')
                s['prenom_cli']=client.get('prenom','')
            else:
                s['nom_cli']='Inconnu'
                s['prenom_cli']=''

        return jsonify(liste), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500  
    

#client
@afficher_bp.route('/clients',methods=['GET'])
def afficherclientstout():
    try:
        liste=list(clients.find())
        for s in liste:
            s['_id']=str(s['_id'])
        return jsonify(liste), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500  

#freelancer
@afficher_bp.route('/freelancers',methods=['GET'])
def afficherfreelancerstout():
    try:
        liste=list(freelancers.find())
        for s in liste:
            s['_id']=str(s['_id'])
        return jsonify(liste), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500  

@afficher_bp.route('/propositions',methods=['POST'])
def afficher():
    try:
        data=request.get_json()
        liste=list(propositions.find({'id_offre':data.get("id_offre")})) 
        for s in liste:
            s['_id']=str(s['_id'])
        return jsonify(liste), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500