from fastapi import FastAPI,Request,HTTPException
from app.routes import route,auth
from app.database.connection import db_init
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.websocket import routes
import asyncio
from app.websocket.routes import manager
from app.websocket.redis.subscriber import (
    redis_subscriber
)

from fastapi.middleware.cors import CORSMiddleware


db_init()
app=FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(route.router)
app.include_router(auth.router)
app.include_router(routes.router)


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.detail
        }
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):

    errors = []
    
    for err in exc.errors():
        errors.append({
            "field": err["loc"][-1],
            "message": err["msg"]
        })

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validation failed",
            "errors": errors
        }
    )


@app.exception_handler(Exception)
async def global_exception_handler(
    request: Request,
    exc: Exception
):
    
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal server error"
        }
    )


@app.on_event("startup")
async def startup():

    asyncio.create_task(
        redis_subscriber(manager)
    )




