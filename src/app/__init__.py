import uuid
from flask import Flask


from app.routes.api import api


app = Flask(__name__)
app.secret_key = uuid.uuid4()

app.register_blueprint(api)
