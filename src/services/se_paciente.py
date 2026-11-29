from databases.interfaces import Record  # type: ignore
from src.exceptions import NotFoundPacienteError
from src.database import database
from src.models.mo_paciente import pacientes
from src.schemas.sc_paciente import PacienteIn, PacienteUpdateIn


class PacienteService:
    async def read_all(self, limit: int,
                       skip: int = 0) -> list[Record]:
        query = pacientes.select().limit(limit).offset(skip)
        return await database.fetch_all(query)

    async def create(self, paciente: PacienteIn) -> int:
        # Verifica se já existe um paciente com o mesmo CPF
        existing_paciente = await self.get_by_cpf(paciente.cpf)
        if existing_paciente:
            from fastapi import HTTPException, status  # type: ignore
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Paciente with this name already exists."
            )
        command = pacientes.insert().values(
            nome=paciente.nome,
            cpf=paciente.cpf,
            idade=paciente.idade,
            telefone=paciente.telefone,
            documento_em_dia=paciente.documento_em_dia,
            pagamento_em_dia=paciente.pagamento_em_dia,
        )
        return await database.execute(command)

    async def read(self, id: int) -> Record:
        return await self.__get_by_id(id)

    async def buscar_por_nome(self, nome: str) -> list[Record]:
        query = pacientes.select().where(pacientes.c.nome.ilike(f"%{nome}%"))
        return await database.fetch_all(query)

    async def obter_estatisticas(self) -> dict:
        todos = await database.fetch_all(pacientes.select())
        if not todos:
            return {"total": 0,
                    "media_idade": 0.0,
                    "mais_novo": None,
                    "mais_velho": None}
        total = len(todos)
        media = round(sum(p["idade"] for p in todos) / total, 1)
        mais_novo = min(todos, key=lambda p: p["idade"])
        mais_velho = max(todos, key=lambda p: p["idade"])
        return {
            "total": total,
            "media_idade": media,
            "mais_novo": {"nome": mais_novo["nome"],
                          "idade": mais_novo["idade"]},
            "mais_velho": {"nome": mais_velho["nome"],
                           "idade": mais_velho["idade"]},
        }

    async def update(self, id: int, paciente: PacienteUpdateIn) -> Record:
        await self.__get_by_id(id)
        data = paciente.model_dump(exclude_unset=True)
        command = pacientes.update().where(pacientes.c.id == id).values(**data)
        await database.execute(command)
        return await self.__get_by_id(id)

    async def delete(self, id: int) -> None:
        await self.__get_by_id(id)
        command = pacientes.delete().where(pacientes.c.id == id)
        await database.execute(command)

    async def __get_by_id(self, id) -> Record:
        query = pacientes.select().where(pacientes.c.id == id)
        paciente = await database.fetch_one(query)
        if not paciente:
            raise NotFoundPacienteError
        return paciente

    async def get_by_cpf(self, cpf: str) -> Record | None:
        query = pacientes.select().where(pacientes.c.cpf == cpf)
        return await database.fetch_one(query)
