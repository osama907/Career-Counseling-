"""
Entry point to launch the backend server directly from the `backend/` directory.
"""
import sys
import os

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BACKEND_DIR)

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

import uvicorn

if __name__ == '__main__':
    print("=" * 60)
    print("Starting AI Career Counseling & Recommendation Server...")
    print("API Documentation: http://localhost:8000/docs")
    print("Health Status    : http://localhost:8000/health")
    print("=" * 60)
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
