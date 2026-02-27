from fastapi import FastAPI
from controller import router

app = FastAPI(title="Status Tracker API")
app.include_router(router)