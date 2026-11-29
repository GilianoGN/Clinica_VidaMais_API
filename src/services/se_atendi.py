from fastapi import HTTPException, status  # type: ignore
from databases.interfaces import Record  # type: ignore
from src.exceptions import NotFoundAtendiError, NotFoundAgendaError
from src.database import database
from src.models.mo_atendi import atendis
from src.models.mo_agenda import agendas
from src.schemas.sc_atendi import AtendiIn, AtendiUpdateIn


class AtendiService:
    async def read_all(self, limit: int = 50,
                       skip: int = 0) -> list[Record]:
        query = atendis.select().limit(limit).offset(skip)
        return await database.fetch_all(query)

    async def read(self, id: int) -> Record:
        return await self.__get_by_id(id)

    async def create(self, atendi: AtendiIn) -> int:
        agenda = await database.fetch_one(
            agendas.select().where(agendas.c.id == atendi.agenda_id)
        )
        if not agenda:
            raise NotFoundAgendaError

        ja_existe = await database.fetch_one(
            atendis.select().where(atendis.c.agenda_id == atendi.agenda_id)
        )
        if ja_existe:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Já existe um atendimento para esta agendamento.",
            )
        
        command = atendis.insert().values(
            agenda_id=atendi.agenda_id,
            data_atendi=atendi.data_atendi,
            evolucao_clinica=atendi.evolucao_clinica,
            diagnostico=atendi.diagnostico,
        )
        return await database.execute(command)

    async def update(self, id: int, atendi: AtendiUpdateIn) -> Record:
        await self.__get_by_id(id)
        data = atendi.model_dump(exclude_unset=True)
        command = atendis.update().where(atendis.c.id == id).values(**data)
        await database.execute(command)
        return await self.__get_by_id(id)

    async def __get_by_id(self, id) -> Record:
        query = atendis.select().where(atendis.c.id == id)
        atendi = await database.fetch_one(query)
        if not atendi:
            raise NotFoundAtendiError
        return atendi
