from flask import Blueprint, request
from flask_cors import CORS

from core.services import format_data_user_service
from core.schema import Response


api = Blueprint("api", __name__, url_prefix="/api/v1")
c = CORS(api, origins=[], methods=["POST"])

@api.post("/")
def extract_data():

    saida = dict(message="", data=dict())
    
    file = request.files.get("image", None)
    try:
        data = format_data_user_service(file.stream)
        return data.model_dump()
    except:
        return Response(
            msg="Ouve um erro ao ler o arquivo.",
            status=False,
            data={}
        )
    