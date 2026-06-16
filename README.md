# Contact Manager

A simple contact management web application with FastAPI backend and React frontend.

## Features

- User authentication (login/register)
- Add, edit, and delete contacts
- Contact categories
- Search and filter contacts
- Clean and responsive UI

## Setup Instructions

### Backend Setup

1. Navigate to the codes directory:
```bash
cd codes
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Run the FastAPI server:
```bash
uvicorn main:app --reload
```

The backend will run on `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd todo-frontend
```

2. Install dependencies (if not already installed):
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:5173`

## Default Login Credentials

- **Username:** admin
- **Password:** admin123

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user

### Contacts
- `GET /contacts/` - Get all contacts
- `POST /contacts/` - Create new contact
- `PUT /contacts/{id}` - Update contact
- `DELETE /contacts/{id}` - Delete contact

### Categories
- `GET /categories/` - Get all categories
- `POST /categories/` - Create new category

## Technologies Used

### Backend
- FastAPI
- SQLModel (SQLite database)
- JWT authentication
- Passlib (password hashing)

### Frontend
- React
- Vite
- Modern CSS with responsive design
