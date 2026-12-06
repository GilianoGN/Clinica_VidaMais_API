from pydantic import BaseModel  # type: ignore
from src.schemas.sc_user import ProfileEnum


# Definição de modelo de saída para usuário
class UserOut(BaseModel):
    id: int
    name: str
    document: str
    profile: ProfileEnum
