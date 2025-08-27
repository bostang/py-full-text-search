# search_engine/core.py

from whoosh.fields import Schema, TEXT, ID
from whoosh.index import create_in, open_dir
from whoosh.qparser import QueryParser
import os
from .. import config

def get_schema():
    """
    Mendefinisikan skema untuk indeks Whoosh.
    """
    return Schema(
        incident_id=ID(stored=True, unique=True),
        summary=TEXT(stored=True),
        notes=TEXT(stored=True)
    )

def get_or_create_index():
    """
    Membuka indeks yang sudah ada atau membuat yang baru jika belum ada.
    """
    if not os.path.exists(config.INDEX_DIR):
        os.makedirs(config.INDEX_DIR)
        return create_in(config.INDEX_DIR, get_schema())
    else:
        return open_dir(config.INDEX_DIR)