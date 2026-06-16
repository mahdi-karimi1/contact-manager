#!/bin/bash

echo "==================================="
echo "Contact Manager - Setup Verification"
echo "==================================="
echo ""

# Check Python
echo "Checking Python..."
if command -v python3 &> /dev/null; then
    echo "✓ Python3 is installed: $(python3 --version)"
else
    echo "✗ Python3 is not installed"
fi
echo ""

# Check Node
echo "Checking Node.js..."
if command -v node &> /dev/null; then
    echo "✓ Node.js is installed: $(node --version)"
else
    echo "✗ Node.js is not installed"
fi
echo ""

# Check npm
echo "Checking npm..."
if command -v npm &> /dev/null; then
    echo "✓ npm is installed: $(npm --version)"
else
    echo "✗ npm is not installed"
fi
echo ""

# Check backend files
echo "Checking backend files..."
if [ -f "codes/main.py" ]; then
    echo "✓ Backend main.py exists"
else
    echo "✗ Backend main.py missing"
fi

if [ -f "codes/requirements.txt" ]; then
    echo "✓ Backend requirements.txt exists"
else
    echo "✗ Backend requirements.txt missing"
fi
echo ""

# Check frontend files
echo "Checking frontend files..."
if [ -f "todo-frontend/src/App.jsx" ]; then
    echo "✓ Frontend App.jsx exists"
else
    echo "✗ Frontend App.jsx missing"
fi

if [ -f "todo-frontend/src/api.js" ]; then
    echo "✓ Frontend api.js exists"
else
    echo "✗ Frontend api.js missing"
fi

if [ -f "todo-frontend/package.json" ]; then
    echo "✓ Frontend package.json exists"
else
    echo "✗ Frontend package.json missing"
fi
echo ""

echo "==================================="
echo "Setup Instructions:"
echo "==================================="
echo "1. Install backend dependencies:"
echo "   cd codes && pip install -r requirements.txt"
echo ""
echo "2. Start backend server:"
echo "   ./start_backend.sh"
echo "   (or: cd codes && uvicorn main:app --reload)"
echo ""
echo "3. In a new terminal, start frontend:"
echo "   ./start_frontend.sh"
echo "   (or: cd todo-frontend && npm run dev)"
echo ""
echo "4. Open browser at http://localhost:5173"
echo ""
echo "Default login: admin / admin123"
echo "==================================="
