# app.py

from flask import Flask, render_template, request, jsonify
from .search_engine.search import search_incidents
from .search_engine.indexer import index_incidents
from .search_engine.search import search_incidents, get_incident_by_id

app = Flask(__name__)

# Jalankan skrip indexing saat server dimulai.
# Note: Ini hanya contoh. Dalam produksi, indexing harus dipicu secara terpisah.
print("Memulai proses indexing insiden...")
index_incidents()
print("Indexing selesai.")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    if query:
        results = search_incidents(query)
        return render_template('search_results.html', query=query, results=results)
    return render_template('search_results.html', query=query, results=[])

# Endpoint API untuk pencarian
@app.route('/api/search', methods=['GET'])
def api_search():
    query = request.args.get('q', '')
    if query:
        results = search_incidents(query)
        return jsonify(results)
    return jsonify([])

@app.route('/incident/<incident_id>')
def show_incident_detail(incident_id):
    incident_details = get_incident_by_id(incident_id)
    if incident_details:
        return render_template('incident_detail.html', details=incident_details)
    else:
        # Jika insiden tidak ditemukan, tampilkan halaman error 404
        return "Insiden tidak ditemukan", 404

if __name__ == '__main__':
    app.run(debug=True)