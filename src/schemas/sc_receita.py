from pydantic import BaseModel  # type: ignore
from datetime import date


# Definição de modelo de entrada para criação de receita
class ReceitaIn(BaseModel):
    atendi_id: int
    medicamentos: str
    posologia: str
    data_emissao: date = date.today()


# Definição de modelo de entrada para atualização de receita
class ReceitaUpdateIn(BaseModel):
    atendi_id: int | None = None
    medicamentos: str | None = None
    posologia: str | None = None
    data_emissao: date | None = None
