import sys
from os.path import abspath, dirname
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

sys.path.insert(0, abspath(dirname(__file__) + "/.."))
sys.path.insert(0, abspath(dirname(__file__) + "/../src"))

from src.config import settings
from src.database import metadata

# Importa todas as tabelas para o Alembic detectar no autogenerate
from models.mo_user import users  # noqa
from models.mo_medico import medicos  # noqa
from models.mo_paciente import pacientes  # noqa
from models.mo_agenda import agendas  # noqa
from models.mo_atendi import atendis  # noqa
from models.mo_exame import exames  # noqa
from models.mo_receita import receitas  # noqa

config = context.config

raw_url = settings.database_url.strip().replace("\r", "").replace("\n", "")
if raw_url.startswith("postgres://"):
    raw_url = raw_url.replace("postgres://", "postgresql://", 1)

config.set_main_option("sqlalchemy.url", raw_url)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = metadata


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()