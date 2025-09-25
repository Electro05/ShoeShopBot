from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardRemove


class KeyboardGenerator:
    @staticmethod
    def start_keyboard():
        builder = InlineKeyboardBuilder()
        builder.button(text='Открыть каталог',callback_data='catalog:start')
        
        builder.adjust(1)
        return builder.as_markup()
    
    
    @staticmethod
    def catalog_keyboard(current_ind:int, mas: list):
        builder = InlineKeyboardBuilder()
        builder.button(text='📥Добавить в корзину📥',callback_data='catalog:add')
        builder.button(text='Проверить корзину',callback_data='basket:check')
        if current_ind != 0:
            builder.button(text='<-------',callback_data='catalog:left')
        if current_ind != len(mas)-1:
            builder.button(text='------->',callback_data='catalog:right')
        builder.adjust(1, 1, 2)
        return builder.as_markup()
    
    @staticmethod
    def basket_keyboard(current_ind:int, mas: list):
        builder = InlineKeyboardBuilder()
        builder.button(text='Удалить из корзины',callback_data='basket:remove')
        builder.button(text='Вернутся в каталог',callback_data='catalog:back')
        if current_ind != 0:
            builder.button(text='<-------',callback_data='basket:left')
        if current_ind != len(mas)-1:
            builder.button(text='------->',callback_data='basket:right')
        builder.adjust(1, 1, 2)
        return builder.as_markup()
    
    @staticmethod
    def remove_keyboard():
        return ReplyKeyboardRemove()