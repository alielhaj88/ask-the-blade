"""Vercel function. All four files in api/ run the same request handler as the local server in app.py."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import Handler  # noqa: E402


class handler(Handler):
    pass
