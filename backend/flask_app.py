from flask import Flask, jsonify, request
from flask_cors import CORS
import database

app = Flask(__name__)
CORS(app)

database.init_db()
database.seed_data()

@app.route('/api/genes', methods=['GET'])
def fetch_genes():
    # Check if the user provided a min_expression in the URL
    min_expr = request.args.get('min_expression', type=float)
    condition = request.args.get('condition', type=str)

    data = database.get_all_genes(min_expr, condition)
    return jsonify(data)

@app.route('/api/stats', methods=['GET'])
def fetch_stats():
    stats = database.get_stats()
    return jsonify(stats)

@app.route('/api/top-gene', methods=['GET'])
def top_gene():
    return jsonify(database.get_top_gene())

if __name__ == '__main__':
    # Run the server on port 5000
    app.run(debug=True, host='0.0.0.0', port=5000)