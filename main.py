# Гостевая книга должна уметь:
#
# Показывать отзывы
# Иметь формочку добавления отзыва
# Отзывы сохранять в БД. Показать sqlite3 (синхронный) и асинхронные штуки типа aiosqlite, aiopg
# Можно добавить простую авторизацию, если останется время
import uvicorn

from routers.feedback import router as feedback_router
from routers.user import router as user_router
from fastapi import FastAPI


app = FastAPI()
app.include_router(feedback_router)
app.include_router(user_router)
