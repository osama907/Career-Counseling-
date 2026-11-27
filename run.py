"""
Main Entry Point to Launch Career Counseling Backend Server
"""

import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import uvicorn

if __name__ == '__main__':
    print("=" * 60)
    print("Starting AI Career Counseling & Recommendation Server...")
    print("API Documentation: http://localhost:8000/docs")
    print("Health Status    : http://localhost:8000/health")
    print("=" * 60)
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)

