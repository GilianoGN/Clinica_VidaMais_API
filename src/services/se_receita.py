from databases.interfaces import Record  # type: ignore
from src.exceptions import NotFoundReceitaError, NotFoundAtendiError
from src.database import database
from src.models.mo_receita import receitas
from src.models.mo_atendi import atendis
from src.schemas.sc_receita import ReceitaIn, ReceitaUpdateIn


class ReceitaService:
    async def read_all(self, limit: int = 50,
                       skip: int = 0) -> list[Record]:
        query = receitas.select().limit(limit).offset(skip)
        return await database.fetch_all(query)

    async def read(self, id: int) -> Record:
        return await self.__get_by_id(id)

    async def create(self, receita: ReceitaIn) -> int:
        atendi = await database.fetch_one(
            atendis.select().where(atendis.c.id == receita.atendi_id)
        )
        if not atendi:
            raise NotFoundAtendiError
        
        command = receitas.insert().values(
            atendi_id=receita.atendi_id,
            medicamentos=receita.medicamentos,
            posologia=receita.posologia,
            data_emissao=receita.data_emissao,
        )
        return await database.execute(command)

    async def update(self, id: int, receita: ReceitaUpdateIn) -> Record:
        await self.__get_by_id(id)
        data = receita.model_dump(exclude_unset=True)
        command = receitas.update().where(receitas.c.id == id).values(**data)
        await database.execute(command)
        return await self.__get_by_id(id)

    async def delete(self, id: int) -> None:
        await self.__get_by_id(id)
        command = receitas.delete().where(receitas.c.id == id)
        await database.execute(command)

    async def imprimir(self, id: int) -> dict:
        receita = await self.__get_by_id(id)
        return {
            "titulo": "RECEITUÁRIO MÉDICO - CLÍNICA VIDA+",
            "receita_id": receita["id"],
            "atendi_id": receita["atendi_id"],
            "data_emissao": str(receita["data_emissao"]),
            "medicamentos": receita["medicamentos"],
            "posologia": receita["posologia"],
            "status_impressao": "Documento formatado para emissão (UC06)",
        }

    async def __get_by_id(self, id) -> Record:
        query = receitas.select().where(receitas.c.id == id)
        receita = await database.fetch_one(query)
        if not receita:
            raise NotFoundReceitaError
        return receita
