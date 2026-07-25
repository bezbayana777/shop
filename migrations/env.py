import asyncio
import os
from logging.config import fileConfig

from dotenv import load_dotenv
from sqlalchemy import pool
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context
from database import Base

# ⚠️ ИМПОРТ ВСЕХ МОДЕЛЕЙ:
# Alembic увидит только те таблицы, чьи классы были импортированы!
from products.models.Product import Product, Style # Импортируй все свои модели
from brands.models.Brand import Brand
from users.models.user import User
load_dotenv()

# Получаем асинхронный URL (должен начинаться с postgresql+asyncpg://)
DATABASE_URL = os.getenv("DATABASE_URL")

config = context.config

# ❌ Убрали '&async_fallback=True'
config.set_main_option("sqlalchemy.url", DATABASE_URL)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Запуск миграций в 'offline' режиме."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection):
    """Выполнение миграций внутри соединения."""
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,  # Отслеживает изменение типов колонок
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Создание асинхронного движка и запуск миграций."""
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        # run_sync выполняет миграцию внутри изолированного синхронного контекста (greenlet)
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """Запуск миграций в 'online' режиме (основной)."""
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()