from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True)
    password: str    

class UserRegister(SQLModel):
    username: str
    password: str

class UserLogin(SQLModel):
    username: str
    password: str


class CategoryBase(SQLModel):
    name: str

class Category(CategoryBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    contacts: List["Contact"] = Relationship(back_populates="category")

class CategoryCreate(CategoryBase):
    pass



class ContactBase(SQLModel):
    name: str
    phone: str
    email: Optional[str] = None
    city: Optional[str] = None
    category_id: Optional[int] = Field(default=None, foreign_key="category.id")

class Contact(ContactBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id") 
    category: Optional[Category] = Relationship(back_populates="contacts")

class ContactCreate(ContactBase):
    pass

class ContactUpdate(SQLModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    city: Optional[str] = None
    category_id: Optional[int] = None
