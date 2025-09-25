from aiogram.fsm.state import State, StatesGroup

class CatalogForm(StatesGroup):
    main_state=State()

class AdminForm(StatesGroup):
    get_name=State()
    get_price=State()
    get_url=State()