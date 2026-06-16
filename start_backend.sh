#!/bin/bash
cd codes
echo "Starting FastAPI backend..."
uvicorn main:app --reload --host 0.0.0.0 --port 8000
