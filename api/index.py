"""Vercel function. Every /api/* request is routed here (see vercel.json), so one process keeps the visitor counts."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import Handler  # noqa: E402


class handler(Handler):
    pass
