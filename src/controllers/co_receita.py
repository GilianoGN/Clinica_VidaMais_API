from fastapi import status, APIRouter, Depends  # type: ignore
from src.schemas.sc_receita import ReceitaIn, ReceitaUpdateIn
from src.views.vi_receita import ReceitasListOut
from src.services.se_receita import ReceitaService
from src.security import get_current_medic_user


router = APIRouter(prefix="/receitas")
service = ReceitaService()


@router.post("/", status_code=status.HTTP_201_CREATED,
             response_model=ReceitasListOut)
async def create_receita(receita: ReceitaIn,
                         admin=Depends(get_current_medic_user)):
    return {**receita.model_dump(), "id": await service.create(receita)}


@router.get("/", response_model=list[ReceitasListOut])
async def list_receitas(limit: int = 50, skip: int = 0,
                        admin=Depends(get_current_medic_user)):
    return await service.read_all(limit=limit, skip=skip)


@router.get("/{id}/imprimir")
async def print_receita(id: int, admin=Depends(get_current_medic_user)):
    return await service.imprimir(id)


@router.get("/{id}", response_model=ReceitasListOut)
async def read_receita(id: int, admin=Depends(get_current_medic_user)):
    return await service.read(id)


@router.patch("/{id}", response_model=ReceitasListOut)
async def update_receita(id: int, receita: ReceitaUpdateIn,
                         admin=Depends(get_current_medic_user)):
    return await service.update(id=id, receita=receita)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT,
               response_model=None)
async def delete_receita(id: int, admin=Depends(get_current_medic_user)):
    await service.delete(id)