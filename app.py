from flask import Flask, jsonify, request
from flask_cors import CORS, cross_origin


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


if __name__ == "__main__":
    app.run(debug=True)
