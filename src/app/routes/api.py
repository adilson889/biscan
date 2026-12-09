from flask import Blueprint, request
from flask_cors import CORS

from core.services import format_data_user_service


api = Blueprint("api", __name__, url_prefix="/api/v1")


c = CORS(api, origins=[], methods=["POST"])

@api.post("/")
def extract_data():

    saida = dict(message="", data=dict())
    
    file = request.files.get("image")
    if file:
        data = format_data_user_service(file.stream)
        if data:
            saida["data"] = data.model_dump()
            saida["message"] = "Dados extraidos com sucess!"
            return saida
        
    saida["message"] = "Arquivo Não encontrado!"
    return saida