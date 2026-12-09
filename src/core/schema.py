from pydantic import BaseModel

TAG = ["MASCULINO", "FEMENINO"]


class User(BaseModel):
    nome:str=""
    provincia:str=""
    nif:str=""

    emitido_em:str=""
    expira_em:str=""
    data_nascimento:str=""
    



