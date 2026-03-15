from flask import Flask, jsonify, request
from flask_cors import CORS, cross_origin


from routes.login import login_bp
from routes.signin import signin_bp

app = Flask(__name__)

CORS(app)


app.register_blueprint(login_bp, url_prefix='/login')
app.register_blueprint(signin_bp, url_prefix='/signin')


if __name__ == "__main__":
    app.run(debug=True)
