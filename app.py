"""Entry point for Vercel (and any host that looks for app.py).

The real application lives in gradebook/api.py.
Run locally with:  uvicorn app:app --reload   (or: uvicorn gradebook.api:app --reload)
"""
from gradebook.api import app

__all__ = ["app"]
