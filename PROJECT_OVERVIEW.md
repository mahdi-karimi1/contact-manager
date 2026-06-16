# Contact Manager - Project Overview

## Project Structure

```
contact-manager/
├── codes/                      # Backend (FastAPI)
│   ├── main.py                # Main FastAPI application
│   ├── models.py              # Database models
│   ├── routes.py              # API endpoints for contacts
│   ├── auth.py                # Authentication endpoints
│   ├── security.py            # JWT & password hashing
│   ├── database.py            # Database configuration
│   ├── requirements.txt       # Python dependencies
│   └── database.db            # SQLite database (auto-created)
│
├── todo-frontend/             # Frontend (React)
│   ├── src/
│   │   ├── App.jsx            # Main app component
│   │   ├── App.css            # Global styles
│   │   ├── Auth.jsx           # Login/Register component
│   │   ├── Auth.css           # Auth styles
│   │   ├── ContactManager.jsx # Contacts CRUD interface
│   │   ├── ContactManager.css # Contact manager styles
│   │   ├── api.js             # API service layer
│   │   └── main.jsx           # Entry point
│   └── package.json           # Node dependencies
│
├── README.md                  # Setup instructions
├── PROJECT_OVERVIEW.md        # This file
├── start_backend.sh           # Backend startup script
├── start_frontend.sh          # Frontend startup script
└── verify_setup.sh            # Setup verification script
```

## Features Implemented

### Backend (FastAPI)
✅ User authentication (register/login with JWT)
✅ Password hashing with bcrypt
✅ Contact CRUD operations (Create, Read, Update, Delete)
✅ Category management
✅ User-specific contact isolation
✅ SQLite database with SQLModel ORM
✅ CORS configuration for frontend
✅ Request logging middleware
✅ Default demo data (admin user + sample contacts)

### Frontend (React)
✅ Login/Register interface
✅ JWT token management (localStorage)
✅ Contact listing with responsive grid layout
✅ Add new contacts with form validation
✅ Edit existing contacts
✅ Delete contacts with confirmation
✅ Category selection dropdown
✅ Add new categories dynamically
✅ Clean, modern UI with gradient backgrounds
✅ Error handling and loading states
✅ Logout functionality

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
  - Body: `{ "username": "string", "password": "string" }`
  - Response: `{ "message": "string", "user_id": int }`

- `POST /auth/login` - Login user
  - Body: `{ "username": "string", "password": "string" }`
  - Response: `{ "token": "string", "message": "string" }`

### Contacts (Requires Authentication)
- `GET /contacts/` - Get all user contacts
  - Headers: `Authorization: Bearer {token}`
  - Query params: `contact_id`, `name`, `city`, `phone` (optional filters)
  - Response: Array of contacts

- `POST /contacts/` - Create new contact
  - Headers: `Authorization: Bearer {token}`
  - Body: `{ "name": "string", "phone": "string", "email": "string?", "city": "string?", "category_id": int? }`
  - Response: Created contact object

- `PUT /contacts/{id}` - Update contact
  - Headers: `Authorization: Bearer {token}`
  - Body: Same as POST (all fields optional)
  - Response: Updated contact object

- `DELETE /contacts/{id}` - Delete contact
  - Headers: `Authorization: Bearer {token}`
  - Response: `{ "message": "string" }`

### Categories
- `GET /categories/` - Get all categories
  - Response: Array of categories

- `POST /categories/` - Create new category
  - Body: `{ "name": "string" }`
  - Response: Created category object

## Database Schema

### User
- id (int, primary key)
- username (string, unique)
- password (string, hashed)

### Contact
- id (int, primary key)
- name (string, required)
- phone (string, required)
- email (string, optional)
- city (string, optional)
- user_id (int, foreign key -> User.id)
- category_id (int, foreign key -> Category.id, optional)

### Category
- id (int, primary key)
- name (string, unique)

## Security Features

1. **Password Security**: Passwords hashed with bcrypt
2. **JWT Authentication**: 24-hour token expiration
3. **User Isolation**: Users can only access their own contacts
4. **CORS Protection**: Configured for specific origins
5. **Input Validation**: FastAPI Pydantic models validate all inputs

## Default Data

On first startup, the backend automatically creates:
- **Admin user**: username=`admin`, password=`admin123`
- **Default categories**: خانواده (Family), دوست (Friend), همکار (Colleague)
- **Sample contacts**: 5 demo contacts for the admin user

## Technologies Used

### Backend
- **FastAPI**: Modern Python web framework
- **SQLModel**: ORM combining SQLAlchemy + Pydantic
- **SQLite**: Lightweight database
- **python-jose**: JWT token creation/validation
- **passlib + bcrypt**: Password hashing
- **uvicorn**: ASGI server

### Frontend
- **React 19**: UI library
- **Vite**: Build tool and dev server
- **Modern CSS**: Responsive design with Flexbox/Grid
- **Fetch API**: HTTP client for backend communication

## Quick Start

1. **Install backend dependencies**:
   ```bash
   cd codes
   pip install -r requirements.txt
   ```

2. **Start backend** (Terminal 1):
   ```bash
   ./start_backend.sh
   # or manually: cd codes && uvicorn main:app --reload
   ```
   Backend runs on: http://localhost:8000

3. **Start frontend** (Terminal 2):
   ```bash
   ./start_frontend.sh
   # or manually: cd todo-frontend && npm run dev
   ```
   Frontend runs on: http://localhost:5173

4. **Open browser** and visit http://localhost:5173

5. **Login** with:
   - Username: `admin`
   - Password: `admin123`

## Testing the Application

1. **Login**: Use admin credentials or register a new account
2. **View Contacts**: See the list of existing contacts
3. **Add Contact**: Fill the form and click "Add Contact"
4. **Edit Contact**: Click "Edit" on any contact card, modify, and update
5. **Delete Contact**: Click "Delete" and confirm
6. **Add Category**: Click "+ Add New Category" and create a custom category
7. **Logout**: Click the logout button in the header

## Notes

- The SQLite database file (`database.db`) is created automatically on first run
- JWT tokens are stored in browser localStorage
- All API calls include proper error handling
- The UI is fully responsive for mobile and desktop
- Persian/Farsi language support included in default categories and messages
