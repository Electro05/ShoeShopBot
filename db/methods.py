import asyncio
from sqlalchemy import select, insert, update
from db.models import User, Goods, Basket, Base
from db.database import session_factory,engine

class SQLMethods():
    
    @staticmethod
    async def create_tables():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        print("Таблицы успешно созданы!")

    @staticmethod
    async def drop_tables():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
        print("Таблицы успешно сброшены!")

    @staticmethod
    async def create_user(id: str | int, status: str):
        id=str(id)
        async with session_factory() as session:
            user=User(tg_id=id,status=status)
            session.add(user)
            await session.commit()

    @staticmethod
    async def get_user_by_id(id: str | int):
        id=str(id)
        async with session_factory() as session:
            query=(
                select(User).filter_by(tg_id=id)
            )
            res=await session.execute(query)
            res=(res.one_or_none())
            if res:
                res=res[0]
                return res
            else:
                return
    
    @staticmethod
    async def get_all_goods():
        async with session_factory() as session:
            query=(
                select(Goods)
            )
            res=await session.execute(query)
            res=(res.all())
            if res:
                return res
            else:
                return
            
    
    @staticmethod
    async def create_good(name: str, price: int, url:str):
        async with session_factory() as session:
            good=Goods(name=name,price=price,img_url=url)
            session.add(good)
            await session.commit()

    @staticmethod
    async def add_to_basket(id_user: int | str, id_goods: int):
        id_user = str(id_user)
        async with session_factory() as session:
            user_result = await session.execute(
                select(User).where(User.tg_id == id_user)
            )
            user = user_result.scalar_one_or_none()
            
            if not user:
                raise ValueError(f"Пользователь с tg_id={id_user} не найден")
            
            basket_result = await session.execute(
                select(Basket).where(
                    Basket.id_user == user.id, 
                    Basket.id_goods == id_goods
                )
            )
            existing_basket = basket_result.scalar_one_or_none()
            
            if existing_basket:
                existing_basket.quantity += 1
                basket_item = existing_basket
            else:
                basket_item = Basket(
                    id_user=user.id,
                    id_goods=id_goods,
                    quantity=1
                )
                session.add(basket_item)
            
            await session.commit()
    
    @staticmethod
    async def remove_from_basket(id: int | str):
        id = int(id)
        f=0
        async with session_factory() as session:
            
            basket_result = await session.execute(
                select(Basket).where(
                    Basket.id == id, 
                )
            )
            existing_basket = basket_result.scalar_one_or_none()
            
            if existing_basket.quantity>1:
                existing_basket.quantity -= 1
            else:
                await session.delete(existing_basket)
                f=1
            
            await session.commit()
        return f
    @staticmethod
    async def get_basket_items_with_names(tg_id: str | int) -> list[tuple[str, Basket]]:
        tg_id = str(tg_id)
        async with session_factory() as session:
            user = await session.scalar(
                select(User).where(User.tg_id == tg_id)
            )
            
            if not user:
                raise ValueError(f"Пользователь с tg_id={tg_id} не найден")
            
            basket_result = await session.execute(
                select(Basket, Goods)
                .join(Basket.goods)
                .where(Basket.id_user == user.id)
            )
            
            basket_items = []
            for basket, goods in basket_result:
                basket_items.append((goods.name, goods.price,goods.img_url, basket.quantity, basket.id))
            
            return basket_items
    

            
if __name__ == "__main__":
    # asyncio.run(SQLMethods.drop_tables())
    # asyncio.run(SQLMethods.create_tables())
    # asyncio.run(SQLMethods.create_good('Кроссовки Адидас 2',20000,"https://cdn.urbanvibes.com/upload/mdm/media_content/resize/0e2/1000_1000_86a0/137056790299.jpg"))
    print(asyncio.run(SQLMethods.get_basket_items(1957878828)))