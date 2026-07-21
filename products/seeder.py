import asyncio
import random
from datetime import datetime
from faker import Faker
from sqlalchemy import select

# Импортируем твои модели и engine из файла database.py
from database import engine, Base, async_session
from models.Product import Style, Brand, Product

fake = Faker('ru_RU')  # Генератор русскоязычных данных

STYLES_DATA = [
    "Casual", "Streetwear", "Oversize", "Business",
    "Sportswear", "Minimalism", "Vintage"
]

CLOTHING_NAMES = [
    "Базовая оверсайз футболка", "Худи с капюшоном", "Свитшот из хлопка",
    "Джинсы прямого кроя", "Брюки карго", "Куртка-бомбер",
    "Джинсовая куртка", "Вязаный свитер", "Шорты спортивные"
]


async def seed_database():
    # 1. Создаем таблицы асинхронно
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2. Открываем асинхронную сессию
    async with async_session() as session:
        # Проверяем, заполнена ли база
        result = await session.execute(select(Product))
        if result.scalars().first():
            print("База данных уже содержит данные. Пропускаем сидинг.")
            return

        print("Начинаем заполнение базы фейковыми данными...")

        # Создаем Стили
        styles = [Style(name=style_name) for style_name in STYLES_DATA]
        session.add_all(styles)
        await session.flush()  # Получаем сгенерированные style_id

        # Создаем Бренды
        brands = []
        for _ in range(5):
            brand = Brand(
                name=fake.company(),
                country=fake.country(),
                founder=fake.name()
            )
            brands.append(brand)
        session.add_all(brands)
        await session.flush()  # Получаем сгенерированные brand_id

        # Создаем Товары
        products = []
        for name in CLOTHING_NAMES:
            product = Product(
                name=name,
                price=round(random.uniform(1500.0, 12000.0), 2),
                description=fake.paragraph(nb_sentences=3),
                style_id=random.choice(styles).style_id,
                brand_id=random.choice(brands).brand_id,
                created_at=datetime.now()
            )
            products.append(product)

        session.add_all(products)

        # Фиксируем все изменения в БД
        await session.commit()
        print(" Успешно создано:")
        print(f" - Стилей: {len(styles)}")
        print(f" - Брендов: {len(brands)}")
        print(f" - Товаров: {len(products)}")


if __name__ == "__main__":
    asyncio.run(seed_database())