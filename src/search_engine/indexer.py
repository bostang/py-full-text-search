# search_engine/indexer.py

import json
import os
from .core import get_or_create_index, get_schema
from .. import config

def index_incidents():
    """
    Membaca file insiden dari direktori dan mengindeksnya ke Whoosh.
    """
    ix = get_or_create_index()
    writer = ix.writer()
    
    indexed_count = 0
    for filename in os.listdir(config.INCIDENTS_DATA_DIR):
        if filename.endswith(".json"):
            filepath = os.path.join(config.INCIDENTS_DATA_DIR, filename)
            with open(filepath, 'r') as f:
                incident_data = json.load(f)
                
                # Tambahkan dokumen ke indeks
                writer.add_document(
                    incident_id=incident_data.get('Incident ID', ''),
                    notes=incident_data.get('Notes', ''),
                    summary=incident_data.get('Summary', '')
                )
                indexed_count += 1
                
    writer.commit()
    print(f"{indexed_count} dokumen insiden berhasil diindeks.")

if __name__ == '__main__':
    index_incidents()