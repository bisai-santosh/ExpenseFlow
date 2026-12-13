from fastapi import FastAPI
from app.core.config import settings

from sqlalchemy import text
from app.core.database import engine

from app.core.init_db import create_tables

from app.schemas.expense import ExpenseCreate, ExpenseResponse, ExpenseUpdate

from app.api.v1.auth import router as auth_router

from app.api.v1.expenses import router as expenses_router

from app.api.v1.categories import router as categories_router
from app.api.v1.dashboard import router as dashboard_router
from app.api.v1.exports import router as exports_router
from app.api.v1.ai_insights import router as ai_insights_router

from app.services.expense_service import (
    create_expense,
    get_user_expenses,
    get_expense_by_id,
    update_expense
)

app = FastAPI(
    title = 'ExpenseFlow API',
    description = "AI-powered Expense Management Platform",
    version = '1.0.0'
)

app.include_router(auth_router, prefix = '/api/v1')
app.include_router(expenses_router, prefix="/api/v1")
app.include_router(categories_router, prefix="/api/v1")
app.include_router(dashboard_router, prefix="/api/v1")
app.include_router(exports_router, prefix="/api/v1")
app.include_router(ai_insights_router, prefix="/api/v1")


@app.get('/health')
def health_check():
    return{
        'status': 'ok',
        'service': 'Expense Flow'
    }



@app.get('/health/database')
def database_health():
    with engine.connect() as connection:
        connection.execute(text('SELECT 1'))

    return{

        "status": "ok",
        "database": "connected"
    }

