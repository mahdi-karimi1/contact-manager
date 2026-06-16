import time
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select, SQLModel

from database import engine
import models
from routes import router as contacts_router, category_router
from auth import router as auth_router
from security import hash_password

@asynccontextmanager
async def lifespan(app: FastAPI):

    SQLModel.metadata.create_all(engine)
    
    with Session(engine) as session:
        default_categories = ["خانواده", "دوست", "همکار"]
        category_map = {}
        for cat_name in default_categories:
            cat = session.exec(select(models.Category).where(models.Category.name == cat_name)).first()
            if not cat:
                cat = models.Category(name=cat_name)
                session.add(cat)
                session.commit()
                session.refresh(cat)
            category_map[cat_name] = cat.id

        user = session.exec(select(models.User)).first()
        if not user:
            user = models.User(
                username="admin", 
                password=hash_password("admin123")
            )
            session.add(user)
            session.commit()
            session.refresh(user)
    
            contacts = [
                models.Contact(name="علی", phone="09121111111", city="تهران", user_id=user.id, category_id=category_map["دوست"]),
                models.Contact(name="مهدی", phone="09122222222", city="اصفهان", user_id=user.id, category_id=category_map["همکار"]),
                models.Contact(name="محسن", phone="09123333333", city="شیراز", user_id=user.id, category_id=category_map["دوست"]),
                models.Contact(name="نیلا", phone="09124444444", city="مشهد", user_id=user.id, category_id=category_map["خانواده"]),
                models.Contact(name="کیا", phone="09125555555", city="تبریز", user_id=user.id, category_id=category_map["همکار"])
            ]
            session.add_all(contacts)
            session.commit()
            
    yield

app = FastAPI(lifespan=lifespan, title="Contact Management API")

origins = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(
        f"Method: {request.method} | "
        f"Path: {request.url.path} | "
        f"Status: {response.status_code} | "
        f"Time: {process_time:.4f}s"
    )
    
    return response

app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
app.include_router(contacts_router, prefix="/contacts", tags=["Contacts"])
app.include_router(category_router)  
