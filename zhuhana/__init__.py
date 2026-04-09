# zhuhana/__init__.py
from .core import ZhuhanaClass
from . import types

def init(api_endpoint: str, token: str) -> ZhuhanaClass:
    return ZhuhanaClass(api_endpoint=api_endpoint, token=token)
