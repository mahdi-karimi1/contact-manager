from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from database import get_session
from models import Contact, ContactCreate, ContactUpdate, User, Category, CategoryCreate
from security import get_current_user

router = APIRouter()

category_router = APIRouter(prefix="/categories", tags=["Categories"])

@category_router.post("/", response_model=Category, status_code=status.HTTP_201_CREATED)
def create_category(category: CategoryCreate, session: Session = Depends(get_session)):
    existing = session.exec(select(Category).where(Category.name == category.name)).first()
    if existing:
        raise HTTPException(status_code=400, detail="این دسته‌بندی از قبل وجود دارد.")
    
    db_category = Category(**category.model_dump())
    session.add(db_category)
    session.commit()
    session.refresh(db_category)
    return db_category

@category_router.get("/", response_model=List[Category])
def get_categories(session: Session = Depends(get_session)):
    categories = session.exec(select(Category)).all()
    return categories


@router.get("/", response_model=List[Contact])
def get_contacts(
    contact_id: Optional[int] = None,
    name: Optional[str] = None,
    city: Optional[str] = None,
    phone: Optional[str] = None,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    query = select(Contact).where(Contact.user_id == current_user.id)
    if contact_id:
        query = query.where(Contact.id == contact_id)
    if name:
        query = query.where(Contact.name.contains(name))
    if city:
        query = query.where(Contact.city.contains(city))
    if phone:
        query = query.where(Contact.phone.contains(phone))
        
    contacts = session.exec(query).all()
    
    if contact_id and not contacts:
        raise HTTPException(status_code=404, detail="مخاطبی با این شناسه یافت نشد.")
        
    return contacts

@router.post("/", response_model=Contact, status_code=status.HTTP_201_CREATED)
def create_contact(
    contact: ContactCreate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    if contact.category_id:
        category = session.get(Category, contact.category_id)
        if not category:
            raise HTTPException(status_code=400, detail="دسته‌بندی نامعتبر است.")

    db_contact = Contact(**contact.model_dump(), user_id=current_user.id)
    session.add(db_contact)
    session.commit()
    session.refresh(db_contact)
    return db_contact

@router.put("/{contact_id}", response_model=Contact)
def update_contact(
    contact_id: int,
    contact_update: ContactUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    db_contact = session.exec(
        select(Contact).where(Contact.id == contact_id, Contact.user_id == current_user.id)
    ).first()
    
    if not db_contact:
        raise HTTPException(status_code=404, detail="مخاطب یافت نشد.")
        
    if contact_update.category_id:
        category = session.get(Category, contact_update.category_id)
        if not category:
            raise HTTPException(status_code=400, detail="دسته‌بندی نامعتبر است.")

    update_data = contact_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_contact, key, value)
        
    session.add(db_contact)
    session.commit()
    session.refresh(db_contact)
    return db_contact

@router.delete("/{contact_id}")
def delete_contact(
    contact_id: int,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    db_contact = session.exec(
        select(Contact).where(Contact.id == contact_id, Contact.user_id == current_user.id)
    ).first()
    
    if not db_contact:
        raise HTTPException(status_code=404, detail="مخاطب یافت نشد.")
        
    session.delete(db_contact)
    session.commit()
    return {"message": "مخاطب با موفقیت حذف شد."}
