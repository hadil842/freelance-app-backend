from datetime import timedelta

from flask import Flask
from flask_cors import CORS, cross_origin
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt
)
from routes.userdata import userdata_bp
from routes.login import login_bp
from routes.signup import signup_bp
from routes.ajout import ajout_bp
from routes.afficher import afficher_bp
from routes.offreservicecompte import offreservcompte_bp 
from routes.accepter import accepter_bp
from routes.rejeter import rejeter_bp
from routes.statistiques import stas_bp

app = Flask(__name__)

CORS(app)


app.register_blueprint(login_bp, url_prefix='/login')
app.register_blueprint(signup_bp, url_prefix='/signup')
app.register_blueprint(ajout_bp, url_prefix='/ajout')
app.register_blueprint(userdata_bp, url_prefix='/userdata')
app.register_blueprint(afficher_bp, url_prefix='/afficher')
app.register_blueprint(offreservcompte_bp, url_prefix='/offreservicecompte')
app.register_blueprint(accepter_bp, url_prefix='/accepter')
app.register_blueprint(rejeter_bp, url_prefix='/rejeter')
app.register_blueprint(stas_bp, url_prefix='/statistiques')

app.config['JWT_SECRET_KEY'] = 'secret123'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=3)
jwt = JWTManager(app)


if __name__ == "__main__":
    app.run(debug=True)

