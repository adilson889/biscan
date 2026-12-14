from typing import Any

from pydantic import BaseModel



class User(BaseModel):
    nome:str=""
    nif:str=""
    validade:str=""
    data_nascimento:str=""

class Response(BaseModel):
    msg:str
    status:bool
    data:User|dict



