from pydantic import BaseModel  # type: ignore


# Definição de modelo de saída para lista de médicos
class PacientesListOut(BaseModel):
    id: int
    nome: str
    cpf: str
    idade: int
    telefone: str
    documento_em_dia: bool
    pagamento_em_dia: bool
