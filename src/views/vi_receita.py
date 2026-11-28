from pydantic import BaseModel  # type: ignore
from datetime import date


# Definição de modelo de saída para lista de receitas
class ReceitasListOut(BaseModel):
    id: int
    atendi_id: int
    medicamentos: str
    posologia: str
    data_emissao: date
