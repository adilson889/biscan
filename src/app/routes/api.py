from flask import Blueprint, request
from flask_cors import CORS

try:
    from src.core.services import format_data_user_service
    from src.core.schema import Response
except ModuleNotFoundError:
    from core.services import format_data_user_service
    from core.schema import Response


api = Blueprint("api", __name__, url_prefix="/api/v1")
CORS(api, origins="*", methods=["POST", "OPTIONS"])


@api.post("/")
def extract_data():
    file = request.files.get("image")

    if file is None or not file.filename:
        return Response(
            msg="Não foi possível encontrar os dados. verifique a qualidade e o QRcode e o parametro 'image'",
            status=False,
            data={},
        ).model_dump(), 400

    try:
        return format_data_user_service(file.stream).model_dump()
    except Exception:
        return Response(
            msg="Ouve um erro ao ler o arquivo.",
            status=False,
            data={},
        ).model_dump(), 422
