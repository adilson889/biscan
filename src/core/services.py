from pathlib import Path

from PIL import Image
from pyzbar.pyzbar import decode

from .schema import User, Response


def extratc_data_to_img_service(img:Path) -> list:
    data = []
    resultados = decode(Image.open(img))

    for codigo in resultados:
        dados:str = codigo.data.decode()
        data.append(dados.split("\r\n"))

    return data

def format_data_user_service(img:Path) -> Response:

    try:
        for data in extratc_data_to_img_service(img):
            tm = len(data)

            if tm == 11:
                return Response(
                    data=User(
                        nome=f"{data[0]} {data[1]}",
                        nif=data[2],
                        validade=data[-3],
                        data_nascimento=data[4],
                    ),
                    msg="Dados extraidos com sucesso!",
                    status=True
                )
    except:
        pass

    return Response(
        msg="Não foi possível encontrar os dados. verifique a qualidade e o QRcode e o parameto 'image'",
        status=False,
        data={}
    )




