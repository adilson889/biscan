import os
import uuid
from flask import Flask, jsonify


from .routes.api import api


app = Flask(__name__)
app.secret_key = uuid.uuid4()

app.register_blueprint(api)

@app.get("/")
def index():
    return jsonify(
        name="BIScan",
        status="online",
        endpoint="/api/v1/",
    )