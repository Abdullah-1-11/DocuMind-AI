from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
import os
from routers import admin,auth,history,user
from fastapi.staticfiles import StaticFiles


app=FastAPI()


base_dir=os.path.dirname(os.path.dirname(__file__))
static_dir=os.path.join(base_dir,"Frontend","Static")

app.mount("/Static",StaticFiles(directory=static_dir),name="Static")
app.add_middleware(SessionMiddleware,secret_key="your_secret_key")

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(admin.router)
app.include_router(history.router)
