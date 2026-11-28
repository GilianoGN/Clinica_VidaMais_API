import sqlalchemy as sa  # type: ignore
from src.database import metadata
from datetime import datetime

# Definição do modelo de dados para a tabela "agendas"
agendas = sa.Table(
    "agendas",
    metadata,
    sa.Column("id", sa.Integer, primary_key=True, index=True),
    sa.Column("paciente_id", sa.Integer, sa.ForeignKey("pacientes.id"),
              nullable=False),
    sa.Column("medico_id", sa.Integer, sa.ForeignKey("medicos.id"),
              nullable=False),
    sa.Column("data_hora", sa.DateTime, default=datetime.now, nullable=False),
    sa.Column("tipo_atendi", sa.String(15), nullable=False,
              default="Normal"),
    sa.Column("status", sa.String(15), nullable=False, default="Agendada"),
    sa.Column("valor_consulta", sa.Float, nullable=False, default=150.0),
    sa.Column("pago", sa.Boolean, nullable=False, default=False),
)
