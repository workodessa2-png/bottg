import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

TOKEN = "8280139686:AAGpz2zcGul7PM2NyzAWru1JBZ0YBVstw0s"
MANAGER_CHAT_ID = -1002793032726  # id группы для анкет

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Состояния анкеты
class Survey(StatesGroup):
    name = State()
    age = State()
    city = State()
    experience = State()
    contact = State()

# Старт
@dp.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    await message.answer("👋 Привет! Давайте пройдем небольшую анкету.\n\nВведите ваше имя:")
    await state.set_state(Survey.name)

# Имя
@dp.message(Survey.name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("🎂 Сколько вам лет?")
    await state.set_state(Survey.age)

# Возраст
@dp.message(Survey.age)
async def get_age(message: types.Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer("🏙 Из какого вы города?")
    await state.set_state(Survey.city)

# Город
@dp.message(Survey.city)
async def get_city(message: types.Message, state: FSMContext):
    await state.update_data(city=message.text)
    await message.answer("💼 Есть ли у вас опыт в этой сфере?")
    await state.set_state(Survey.experience)

# Опыт
@dp.message(Survey.experience)
async def get_experience(message: types.Message, state: FSMContext):
    await state.update_data(experience=message.text)
    await message.answer("☎️ Оставьте ваш номер телефона или @username для связи")
    await state.set_state(Survey.contact)

# Контакты и финал
@dp.message(Survey.contact)
async def finish(message: types.Message, state: FSMContext):
    await state.update_data(contact=message.text)
    data = await state.get_data()

    text = (
        f"📋 Новая анкета:\n\n"
        f"👤 Имя: {data['name']}\n"
        f"🎂 Возраст: {data['age']}\n"
        f"🏙 Город: {data['city']}\n"
        f"💼 Опыт: {data['experience']}\n"
        f"☎️ Контакты: {data['contact']}\n\n"
        f"🆔 @{message.from_user.username or 'без username'} (id: {message.from_user.id})"
    )

    # Отправляем в группу
    await bot.send_message(MANAGER_CHAT_ID, text)

    # Пользователю
    await message.answer("✅ Спасибо! Ваша анкета отправлена, менеджер скоро свяжется с вами.")

    # Сброс состояния
    await state.clear()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())