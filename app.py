from datetime import timedelta

from flask import Flask
from flask_cors import CORS, cross_origin
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt
)

from routes.login import login_bp
from routes.signin import signin_bp
from routes.service import service_bp
from routes.offre import offre_bp
app = Flask(__name__)

CORS(app)


app.register_blueprint(login_bp, url_prefix='/login')
app.register_blueprint(signin_bp, url_prefix='/signin')
app.register_blueprint(offre_bp, url_prefix='/offre')
app.register_blueprint(service_bp, url_prefix='/service')

app.config['JWT_SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=5)



if __name__ == "__main__":
    app.run(debug=True)

jwt = JWTManager(app)