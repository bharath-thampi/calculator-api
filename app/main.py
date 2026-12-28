# from fastapi import FastAPI

# # Create FastAPI application
# app = FastAPI(
#     title="Calculator API",
#     description="A simple calculator backend using FastAPI",
#     version="1.0.0",
# )


# @app.get("/")
# def home():
#     return {"message": "Welcome to Calculator API"}


from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="Calculator API", description="A simple calculator backend", version="1.0.0"
)


app.include_router(router)


@app.get("/")
def home():
    return {"message": "Welcome to Calculator API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
