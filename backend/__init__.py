"""
Backend package for SnapClass Attendance System.
Contains database access, face recognition pipeline, voice recognition pipeline, and REST API routes.
"""
from backend.app import app, create_app

__all__ = ["app", "create_app"]
