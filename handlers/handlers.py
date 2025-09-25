from aiogram import Bot, Dispatcher, F, types
from aiogram.types import Message, CallbackQuery, InputMediaPhoto
from aiogram.utils.markdown import link
from aiogram.filters import CommandStart, Command
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton, \
    ReplyKeyboardRemove
from db.methods import SQLMethods
from config import settings
from utils.keyboards import KeyboardGenerator
from utils.states import CatalogForm, AdminForm

bot = Bot(token=settings.BOT_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)


@dp.message(CommandStart())
async def send_start(message: Message, state: FSMContext):
    user_id = message.from_user.id
    res=await SQLMethods.get_user_by_id(user_id)
    if res:
        match res.status:
            case 'admin': await message.answer('/admin',reply_markup=KeyboardGenerator.start_keyboard())
            case 'user': 
                await message.answer('Добро пожаловать в магазин!',reply_markup=KeyboardGenerator.start_keyboard())

    else:
        await SQLMethods.create_user(id=user_id,status='user')
        await message.answer('Добро пожаловать в магазин!',reply_markup=KeyboardGenerator.start_keyboard())

@dp.callback_query(lambda x: x.data.startswith('catalog:'))
async def catalog_handler(call: CallbackQuery, state: FSMContext):
    ans=call.data.split(':')[1]
    if ans == 'start':
        await state.set_state(CatalogForm.main_state)
        mas=await SQLMethods.get_all_goods()
        if mas:
            await state.update_data(mas=mas)
            ind=0
            await state.update_data(ind=ind)
            name, price, url = mas[ind][0].name, mas[ind][0].price, mas[ind][0].img_url
            media = InputMediaPhoto(media=url, caption=f'Наименование: {name}\nЦена: {price} руб.')
            await call.message.edit_media(media, reply_markup=KeyboardGenerator.catalog_keyboard(ind, mas))
        else:
            await state.clear()
            await call.message.answer('В магазине нет товаров!')
    elif ans == 'left':
        data = (await state.get_data())
        ind, mas = data['ind'], data['mas']
        ind-=1
        await state.update_data(ind=ind)
        name, price, url = mas[ind][0].name, mas[ind][0].price, mas[ind][0].img_url
        media = InputMediaPhoto(media=url, caption=f'Наименование: {name}\nЦена: {price} руб.')
        await call.message.edit_media(media, reply_markup=KeyboardGenerator.catalog_keyboard(ind, mas))
    elif ans == 'right':
        data = (await state.get_data())
        ind, mas = data['ind'], data['mas']
        ind+=1
        await state.update_data(ind=ind)
        name, price, url = mas[ind][0].name, mas[ind][0].price, mas[ind][0].img_url
        media = InputMediaPhoto(media=url, caption=f'Наименование: {name}\nЦена: {price} руб.')
        await call.message.edit_media(media, reply_markup=KeyboardGenerator.catalog_keyboard(ind, mas))
    elif ans == 'add':
        data = (await state.get_data())
        ind, mas = data['ind'], data['mas']
        id = mas[ind][0].id
        
        await SQLMethods.add_to_basket(call.from_user.id,id)
        
        await call.answer(text='Товар добавлен в корзину')
        
    elif ans == 'back':
        data = (await state.get_data())
        ind, mas = data['ind'], data['mas']
        name, price, url = mas[ind][0].name, mas[ind][0].price, mas[ind][0].img_url
        media = InputMediaPhoto(media=url, caption=f'Наименование: {name}\nЦена: {price} руб.')
        await call.message.edit_media(media, reply_markup=KeyboardGenerator.catalog_keyboard(ind, mas))
    
    

@dp.callback_query(lambda x: x.data.startswith('basket:'))
async def basket_handler(call: CallbackQuery, state: FSMContext):
    ans=call.data.split(':')[1]
    if ans == 'left':
        data = (await state.get_data())
        basket_ind, basket = data['basket_ind'], data['basket']
        basket_ind-=1
        await state.update_data(basket_ind=basket_ind)
        name, price, url, quantity = basket[basket_ind][0], basket[basket_ind][1], basket[basket_ind][2], basket[basket_ind][3]
        media = InputMediaPhoto(media=url, caption=f'Наименование: {name}\nЦена: {price} руб.\nКоличество: {quantity} шт.')
        await call.message.edit_media(media, reply_markup=KeyboardGenerator.basket_keyboard(basket_ind, basket))
    elif ans == 'right':
        data = (await state.get_data())
        basket_ind, basket = data['basket_ind'], data['basket']
        basket_ind+=1
        await state.update_data(basket_ind=basket_ind)
        name, price, url, quantity = basket[basket_ind][0], basket[basket_ind][1], basket[basket_ind][2], basket[basket_ind][3]
        media = InputMediaPhoto(media=url, caption=f'Наименование: {name}\nЦена: {price} руб.\nКоличество: {quantity} шт.')
        await call.message.edit_media(media, reply_markup=KeyboardGenerator.basket_keyboard(basket_ind, basket))
    elif ans == 'check':
        res=await SQLMethods.get_basket_items_with_names(call.from_user.id)
        if res:
            await state.update_data(basket=res)
            basket_ind=0
            await state.update_data(basket_ind=basket_ind)
            name, price, img_url, quantity, basket_id = res[basket_ind]
            media = InputMediaPhoto(media=img_url, caption=f'Наименование: {name}\nЦена: {price} руб.\nКоличество: {quantity} шт.')
            await call.message.edit_media(media, reply_markup=KeyboardGenerator.basket_keyboard(basket_ind, res))
        else:
            await call.answer('Корзина пустая')
    
    elif ans == 'remove':
        data = (await state.get_data())
        basket_ind, basket = data['basket_ind'], data['basket']
        name, price, img_url, quantity, basket_id = basket[basket_ind]
        f=await SQLMethods.remove_from_basket(basket_id)
        
        await call.answer(text='Товар удален из корзины')
        res=await SQLMethods.get_basket_items_with_names(call.from_user.id)
        if res:
            await state.update_data(basket=res)
            if f:
                basket_ind=0
                await state.update_data(basket_ind=basket_ind)
            name, price, img_url, quantity, basket_id = res[basket_ind]
            media = InputMediaPhoto(media=img_url, caption=f'Наименование: {name}\nЦена: {price} руб.\nКоличество: {quantity} шт.')
            await call.message.edit_media(media, reply_markup=KeyboardGenerator.basket_keyboard(basket_ind, res))
        else:
            await call.message.answer(text='Нет товаров в корзине')
            await call.message.delete()
            

@dp.message(Command('admin'))
async def send_admin(message: Message, state: FSMContext):
    res=await SQLMethods.get_user_by_id(message.from_user.id)
    if res:
        if res.status=='admin':
            await state.set_state(AdminForm.get_name)
            await message.answer('Введите название товара:')

@dp.message(AdminForm.get_name)
async def get_name_handler(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(AdminForm.get_price)
    await message.answer('Введите цену товара:')


@dp.message(AdminForm.get_price)
async def get_price_handler(message: Message, state: FSMContext):
    try:
        await state.update_data(price=int(message.text))
        await state.set_state(AdminForm.get_url)
        await message.answer('Отправьте ссылку на фото:')
    except:
        await message.answer('Введите число!')


@dp.message(AdminForm.get_url)
async def get_price_handler(message: Message, state: FSMContext):
    data=await state.get_data()
    name,price=data['name'],data['price']
    url=message.text
    try:
        await SQLMethods.create_good(name,price,url)
        await message.answer_photo(photo=url,caption=f'Товар добавлен:\nНаименование: {name}\nЦена: {price}')
    except:
        await message.answer('Возникла ошибка!')