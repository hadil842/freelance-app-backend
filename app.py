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
from routes.service import service_bp
from routes.offre import offre_bp
app = Flask(__name__)

CORS(app)


app.register_blueprint(login_bp, url_prefix='/login')
app.register_blueprint(signup_bp, url_prefix='/signup')
app.register_blueprint(offre_bp, url_prefix='/offre')
app.register_blueprint(service_bp, url_prefix='/service')
app.register_blueprint(userdata_bp, url_prefix='/userdata')
app.config['JWT_SECRET_KEY'] = 'secret123'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=2)
jwt = JWTManager(app)


if __name__ == "__main__":
    app.run(debug=True)

