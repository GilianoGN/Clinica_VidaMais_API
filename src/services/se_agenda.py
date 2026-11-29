# from datetime import datetime
from fastapi import HTTPException, status  # type: ignore
from databases.interfaces import Record  # type: ignore
from src.exceptions import NotFoundAgendaError, NotFoundPacienteError
from src.exceptions import NotFoundMedicoError
from src.database import database
from src.models.mo_agenda import agendas
from src.models.mo_paciente import pacientes
from src.models.mo_medico import medicos
from src.schemas.sc_agenda import AgendaIn, AgendaUpdateIn, TipoAtendi
from src.schemas.sc_agenda import StatusAgenda


class AgendaService:
    @staticmethod
    def validar_triagem_logica(
        tem_agendamento: bool,
        documento_em_dia: bool,
        medico_disponivel: bool,
        pagamento_em_dia: bool,
        tipo_atendi: TipoAtendi
    ) -> bool:
        # Implementa as Tabelas Verdade do Passo3 (CN e EM).
        a = tem_agendamento
        b = documento_em_dia
        c = medico_disponivel
        d = pagamento_em_dia
        if tipo_atendi == TipoAtendi.NORM:
            return ((a and b and c) or (b and c and d))
        return (c and (b or d))

    async def read_all(self, limit: int = 50,
                       skip: int = 0) -> list[Record]:
        query = (
            agendas.select()
            .order_by(agendas.c.data_hora.asc())
            .limit(limit)
            .offset(skip)
        )
        return await database.fetch_all(query)

    async def listar_fila_fifo(self) -> list[Record]:
        # Passo 4: Retorna pacientes confirmando por chegada (FIFO).
        query = (
            agendas.select()
            .where(agendas.c.status == StatusAgenda.CONF.value)
            .order_by(agendas.c.data_hora.asc())
        )
        return await database.fetch_all(query)

    async def chamar_proximo_fifo(self) -> Record:
        # Passo 4 (QEQUEUE): Remove o primeiro da fila e marca como Realizada.
        query = (
            agendas.select()
            .where(agendas.c.status == StatusAgenda.CONF.value)
            .order_by(agendas.c.data_hora.asc())
        )
        proximo = await database.fetch_one(query)
        if not proximo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="A fila de atendimento FIFO está vazia.",
            )
        command = (
            agendas.update()
            .where(agendas.c.id == proximo["id"])
            .values(status=StatusAgenda.REAL.value)
        )
        await database.execute(command)
        return await self.__get_by_id(proximo["id"])

    async def create(self, agenda: AgendaIn) -> int:
        m = "Triagem lógica negada para modalidade"
        paciente = await database.fetch_one(
            pacientes.select().where(pacientes.c.id == agenda.paciente_id)
        )
        if not paciente:
            raise NotFoundPacienteError

        medico = await database.fetch_one(
            medicos.select().where(medicos.c.id == agenda.medico_id)
        )
        if not medico:
            raise NotFoundMedicoError

        # Aplica Triagem Booleana (Passo 3)
        liberado = self.validar_triagem_logica(
            tem_agendamento=True,
            documento_em_dia=paciente["documento_em_dia"],
            medico_disponivel=medico["disponivel"],
            pagamento_em_dia=paciente["pagamento_em_dia"] or agenda.pago,
            tipo_atendi=agenda.tipo_atendi,
        )
        if not liberado:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"{m} {agenda.tipo_atendi.value}.",
            )

        command = agendas.insert().values(
            data_hora=agenda.data_hora,
            paciente_id=agenda.paciente_id,
            medico_id=agenda.medico_id,
            tipo_atendi=agenda.tipo_atendi.value,
            status=agenda.status.value,
            valor_consulta=agenda.valor_consulta,
            pago=agenda.pago,
        )
        return await database.execute(command)

    async def cancelar_pelo_medico(self, id: int) -> Record:
        # Permite ao médico cancelar apenas agendas não realizadas.
        agenda = await self.__get_by_id(id)
        if agenda["status"] == StatusAgenda.REAL.value:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Não é possível cancelar uma consulta já realizada.",
            )
        command = (
            agendas.update()
            .where(agendas.c.id == id)
            .values(status=StatusAgenda.CANC.value)
        )
        await database.execute(command)
        return await self.__get_by_id(id)

    async def read(self, id: int) -> Record:
        return await self.__get_by_id(id)

    async def update(self, id: int, agenda: AgendaUpdateIn) -> Record:
        await self.__get_by_id(id)
        data = agenda.model_dump(exclude_unset=True)
        if "tipo_atendi" in data and data["tipo_atendi"] is not None:
            data["tipo_atendi"] = data["tipo_atendi"].value
        if "status" in data and data["status"] is not None:
            data["status"] = data["status"].value
        command = agendas.update().where(agendas.c.id == id).values(**data)
        await database.execute(command)
        return await self.__get_by_id(id)

    async def delete(self, id: int) -> None:
        await self.__get_by_id(id)
        command = agendas.delete().where(agendas.c.id == id)
        await database.execute(command)

    async def __get_by_id(self, id) -> Record:
        query = agendas.select().where(agendas.c.id == id)
        agenda = await database.fetch_one(query)
        if not agenda:
            raise NotFoundAgendaError
        return agenda
