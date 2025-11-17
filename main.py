from fastapi import FastAPI
from endpoints.training import router as train_router
from endpoints.inference import router as inference_router

app = FastAPI()

app.include_router(train_router)
app.include_router(inference_router)

@app.get("/")
def root():
    return {"message": "Go to /docs# to test endpoints"}
