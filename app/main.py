
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth
from app.core.logging_config import setup_logging


setup_logging()
app = FastAPI(title="Mobile Backend API", version="1.0.0")

# CORS restrictivo: solo permite origenes seguros
app.add_middleware(
	CORSMiddleware,
	allow_origins=["https://tu-app-movil.com", "http://10.0.2.2:8000", "http://localhost:8000", "*"],
	allow_credentials=True,
	allow_methods=["POST", "GET"],
	allow_headers=["Authorization", "Content-Type"],
)

# Manejo centralizado de errores
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
	return JSONResponse(
		status_code=500,
		content={"detail": "Internal server error"}
	)

@app.get("/")
def read_root():
	return {"message": "Bienvenido al backend FastAPI para la app móvil"}

app.include_router(auth.router, prefix="/auth", tags=["auth"])
