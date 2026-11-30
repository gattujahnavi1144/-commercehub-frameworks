from fastapi import FastAPI
from fastapi.responses import JSONResponse

from database import Base, engine
from routes import router
from service import InvalidProductError, ProductNotFoundError
import models
from config import settings


Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, debug=settings.debug)
app.include_router(router)

@app.get("/")
def home():
    return {"framework": "FastAPI"}


@app.exception_handler(ProductNotFoundError)
async def not_found_handler(request, exc):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(InvalidProductError)
async def invalid_product_handler(request, exc):
    return JSONResponse(status_code=422, content={"detail": str(exc)})

import time
from fastapi import Request
 
@app.middleware("http")
async def timing_middleware(request: Request, call_next):
    start = time.perf_counter()
    print("FastAPI: Request received", request.url.path)
    response = await call_next(request)
    elapsed = (time.perf_counter() - start) * 1000
    response.headers["X-Process-Time-ms"] = f"{elapsed:.2f}"
    print(f"FastAPI: Completed in {elapsed:.2f} ms")
    return response


from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Content-Type", "Authorization"],
)
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "127.0.0.1"],
)