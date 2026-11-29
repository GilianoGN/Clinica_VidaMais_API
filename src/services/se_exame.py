from databases.interfaces import Record  # type: ignore
from src.exceptions import NotFoundExameError, NotFoundAtendiError
from src.database import database
from src.models.mo_exame import exames
from src.models.mo_atendi import atendis
from src.schemas.sc_exame import ExameIn, ExameUpdateIn


class ExameService:
    async def read_all(self, limit: int = 50,
                       skip: int = 0) -> list[Record]:
        query = exames.select().limit(limit).offset(skip)
        return await database.fetch_all(query)

    async def read(self, id: int) -> Record:
        return await self.__get_by_id(id)

    async def create(self, exame: ExameIn) -> int:
        atendi = await database.fetch_one(
            atendis.select().where(atendis.c.id == exame.atendi_id)
        )
        if not atendi:
            raise NotFoundAtendiError
        
        command = exames.insert().values(
            atendi_id=exame.atendi_id,
            nome_exame=exame.nome_exame,
            resultado=exame.resultado,
            valor_exame=exame.valor_exame,
            status=exame.status
        )
        return await database.execute(command)

    async def update(self, id: int, exame: ExameUpdateIn) -> Record:
        await self.__get_by_id(id)
        data = exame.model_dump(exclude_unset=True)
        command = exames.update().where(exames.c.id == id).values(**data)
        await database.execute(command)
        return await self.__get_by_id(id)

    async def delete(self, id: int) -> None:
        await self.__get_by_id(id)
        command = exames.delete().where(exames.c.id == id)
        await database.execute(command)

    async def __get_by_id(self, id) -> Record:
        query = exames.select().where(exames.c.id == id)
        exame = await database.fetch_one(query)
        if not exame:
            raise NotFoundExameError
        return exame
