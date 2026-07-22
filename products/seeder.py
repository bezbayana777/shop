import asyncio
import random
from datetime import datetime

from sqlalchemy import select, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from brands.models.Brand import Brand
from database import Base, async_session  # Укажи свои импорты для Base и async_session
from models.Product import Style, Color, Product, ProductImage



# 📸 Список реальных, прямых URL на фотографии одежды с Unsplash
REAL_CLOTHES_IMAGES = [
    "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=800&auto=format&fit=crop",  # Футболка
    "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&auto=format&fit=crop",  # Кроссовки Nike
    "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=800&auto=format&fit=crop",  # Кожаная куртка
    "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=800&auto=format&fit=crop",  # Куртка/Пальто
    "https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?w=800&auto=format&fit=crop",  # Черная футболка
    "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=800&auto=format&fit=crop",  # Джинсовка
    "https://images.unsplash.com/photo-1560343090-f0409e92791a?w=800&auto=format&fit=crop",  # Обувь
    "https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?w=800&auto=format&fit=crop",  # Свитшот
    "https://images.unsplash.com/photo-1618354691373-d851c5c3a990?w=800&auto=format&fit=crop",  # Базовая худи
    "https://images.unsplash.com/photo-1584370848010-d7fe6bc767ec?w=800&auto=format&fit=crop",  # Джинсы
]


async def seed_database():
    async with async_session() as session:
        # 1. Создаем бренды (теперь с обязательными полями country!)
        # Замени блок brands_data в скрипте seed_data.py на этот:
        brands_data = [
            {"name": "Nike", "country": "США", "founder": "Фил Найт и Билл Бауэрман"},
            {"name": "Adidas", "country": "Германия", "founder": "Адольф Дасслер"},
            {"name": "Puma", "country": "Германия", "founder": "Рудольф Дасслер"},
            {"name": "Zara", "country": "Испания", "founder": "Амансио Ортега"},
            {"name": "Uniqlo", "country": "Япония", "founder": "Тадаси Янаи"},
            {"name": "ASOS", "country": "Великобритания", "founder": "Ник Робертсон и Квентин Гриффитс"},
        ]

        brands = [Brand(**b_info) for b_info in brands_data]
        session.add_all(brands)

        # 2. Создаем стили (Style)
        styles_data = ["Casual", "Streetwear", "Sport", "Oversize", "Classic"]
        styles = [Style(name=name) for name in styles_data]
        session.add_all(styles)

        # 3. Создаем цвета (Color)
        colors_data = ["Черный", "Белый", "Серый", "Красный", "Синий", "Бежевый"]
        colors = [Color(name=name) for name in colors_data]
        session.add_all(colors)

        # Фиксируем справочники в БД, чтобы получить их первичные ключи (ID)
        await session.commit()

        # Загружаем созданные объекты с заполненными ID
        db_brands = (await session.execute(select(Brand))).scalars().all()
        db_styles = (await session.execute(select(Style))).scalars().all()
        db_colors = (await session.execute(select(Color))).scalars().all()

        # 4. Создаем товары (Product)
        products_info = [
            ("Базовая хлопковая футболка", 2490.00, "Удобная футболка из 100% хлопка на каждый день."),
            ("Кроссовки Urban Runner", 8990.00, "Легкие дышащие кроссовки для бега и прогулок."),
            ("Кожаная куртка Biker", 14990.00, "Стильная куртка из эко-кожи с металлической фурнитурой."),
            ("Джинсы Regular Fit", 4500.00, "Классические джинсы прямого кроя."),
            ("Худи Oversize", 3990.00, "Теплое оверсайз худи с начесом и капюшоном."),
            ("Джинсовая куртка Vintage", 6200.00, "Куртка из плотного денима в винтажном стиле."),
            ("Свитшот Minimal", 3200.00, "Минималистичный свитшот без лишних деталей."),
            ("Пальто Wool Blend", 18500.00, "Элегантное пальто с добавлением шерсти."),
        ]

        created_products = []
        for name, price, description in products_info:
            product = Product(
                name=name,
                price=price,
                description=description,
                style_id=random.choice(db_styles).style_id,
                brand_id=random.choice(db_brands).brand_id,
                created_at=datetime.now()
            )
            session.add(product)
            created_products.append(product)

        await session.commit()

        # 5. Создаем изображения товаров (ProductImage)
        images_to_add = []

        for product in created_products:
            # Выбираем случайно от 1 до 3 изображений для каждого товара
            num_images = random.randint(1, 3)
            selected_urls = random.sample(REAL_CLOTHES_IMAGES, k=num_images)

            for index, url in enumerate(selected_urls):
                image = ProductImage(
                    product_id=product.product_id,
                    color_id=random.choice(db_colors).color_id,
                    image_url=url,
                    is_main=(index == 0)  # Первая картинка помечается как главная
                )
                images_to_add.append(image)

        session.add_all(images_to_add)
        await session.commit()

        print("🎉 База данных успешно заполнена! Все NOT NULL ограничения соблюдены.")


if __name__ == "__main__":
    asyncio.run(seed_database())