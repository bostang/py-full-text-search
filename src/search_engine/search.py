# search_engine/search.py

from whoosh.qparser import QueryParser
from .core import get_or_create_index
import os
from .. import config
import json


def search_incidents(query_str):
    """
    Melakukan pencarian full-text terhadap indeks insiden.
    """
    ix = get_or_create_index()
    results = []
    
    with ix.searcher() as searcher:
        # Gunakan QueryParser untuk mencari di semua bidang teks
        parser = QueryParser("notes", ix.schema)
        
        try:
            query = parser.parse(query_str)
            search_results = searcher.search(query, limit=10) # Batasi hasil ke 10
            
            for hit in search_results:
                results.append({
                    'incident_id': hit['incident_id'],
                    'summary': hit['summary'],
                    'notes_highlight': hit.highlights("notes")
                })
        except Exception as e:
            print(f"Error saat parsing kueri: {e}")
            
    return results

def get_incident_by_id(incident_id):
    """
    Mengambil detail lengkap insiden dari file JSON.
    """
    file_path = os.path.join(config.INCIDENTS_DATA_DIR, f"{incident_id}.json")
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return json.load(f)
    return None