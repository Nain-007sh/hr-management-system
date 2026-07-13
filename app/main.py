from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.db.database import test_db_connection, create_tables
from app.api.employees import router as employee_router
from app.api.auth import router as auth_router

# Lifespan context manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print(f"🚀 Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    print(f"🔧 Debug Mode: {settings.DEBUG}")
    print("📊 Testing database connection...")
    
    if test_db_connection():
        print("✅ Database connection successful!")
    else:
        print("❌ Database connection failed! Check your .env file")
    
    if settings.DEBUG:
        print("📝 Creating database tables...")
        create_tables()
        print("✅ Tables created successfully!")
    
    yield  # Application run hoti hai
    
    # Shutdown
    print(f"🛑 Shutting down {settings.APP_NAME}")

# FastAPI app instance
app = FastAPI(
    title=settings.APP_NAME + " API",
    description=f"{settings.APP_NAME} Backend - Enterprise HR Management System",
    version=settings.APP_VERSION,
    lifespan=lifespan
)

# ✅ CORS middleware - ALLOW FRONTEND
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(employee_router)
app.include_router(auth_router)

# ---------- ROUTES ----------

@app.get("/")
async def root():
    return {
        "message": f"Welcome to {settings.APP_NAME} API",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "debug": settings.DEBUG
    }

@app.get("/db-status")
async def db_status():
    is_connected = test_db_connection()
    return {
        "database_connected": is_connected,
        "status": "ok" if is_connected else "error",
        "message": "Database connection successful" if is_connected else "Database connection failed"
    }

@app.get("/ping")
async def ping():
    return {"ping": "pong!", "timestamp": "2026-07-13"}