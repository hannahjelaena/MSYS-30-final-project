#main.py

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import heapq
import math
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')
CORS(app)

# -----------------------
# Campus nodes and graph
# -----------------------
NODES = [
    "Gonzaga",
    "JSEC",
    "Dorm",
    "New Rizal Library",
    "Old Rizal Library",
    "SEC A",
    "SEC B",
    "SEC C",
    "CTC",
    "SOM",
    "Faura",
    "Colayco",
    "Kostka",
    "Berchmans",
    "Xavier",
    "Ebai's",
    "IRH"
]


GRAPH = {
    "Gonzaga": [
        ("SEC C", 80),
        ("JSEC", 110)
    ],

    "SEC C": [
        ("Gonzaga", 80),
        ("Faura", 110),
        ("SEC B", 60)
    ],

    "SEC B": [
        ("SEC C", 60),
        ("SEC A", 70)
    ],

    "SEC A": [
        ("SEC B", 70),
        ("CTC", 90)
    ],

    "CTC": [
        ("SEC A", 90),
        ("SOM", 120),
        ("Colayco", 85)
    ],

    "SOM": [
        ("CTC", 120),
        ("Faura", 100)
    ],

    "Faura": [
        ("SEC C", 110),
        ("SOM", 100),
        ("Colayco", 70),
        ("New Rizal Library", 150)
    ],

    "Colayco": [
        ("Faura", 70),
        ("CTC", 85),
        ("Kostka", 120),
        ("New Rizal Library", 100)
    ],

    "Kostka": [
        ("Colayco", 120),
        ("Berchmans", 90)
    ],

    "Berchmans": [
        ("Kostka", 90),
        ("Xavier", 70)
    ],

    "Xavier": [
        ("Berchmans", 70),
        ("Old Rizal Library", 60)
    ],

    "Old Rizal Library": [
        ("Xavier", 60),
        ("New Rizal Library", 110)
    ],

    "New Rizal Library": [
        ("Faura", 150),
        ("Colayco", 100),
        ("Old Rizal Library", 110),
        ("Dorm", 130)
    ],

    "Dorm": [
        ("New Rizal Library", 130),
        ("JSEC", 140)
    ],

    "JSEC": [
        ("Gonzaga", 110),
        ("Dorm", 140)
    ]
}

# -----------------------
# Food stalls
# -----------------------
STALLS = [

    # ================= JSEC =================
    {"id": 1, "name": "The Breakfast Club", "node": "JSEC", "price": 120, "rating": 4.4, "wait": 6, "cuisine": "All-day Breakfast", "image": "images/foodpic.png", "desc": "Breakfast meals and rice bowls."},
    {"id": 2, "name": "Hikori", "node": "JSEC", "price": 150, "rating": 4.6, "wait": 8, "cuisine": "Japanese", "image": "/frontend/images/jsec/hikori.png", "desc": "Japanese comfort food."},
    {"id": 3, "name": "Baoba", "node": "JSEC", "price": 110, "rating": 4.5, "wait": 5, "cuisine": "Asian Fusion", "image": "/frontend/images/jsec/baoba.png", "desc": "Asian rice bowls."},
    {"id": 4, "name": "Yatako", "node": "JSEC", "price": 100, "rating": 4.2, "wait": 6, "cuisine": "Japanese", "image": "/frontend/images/jsec/yatako.png", "desc": "Takoyaki and street food."},
    {"id": 5, "name": "Kahlo", "node": "JSEC", "price": 130, "rating": 4.3, "wait": 7, "cuisine": "Mexican", "image": "/frontend/images/jsec/kahlo.png", "desc": "Mexican inspired meals."},
    {"id": 6, "name": "Mongch", "node": "JSEC", "price": 140, "rating": 4.5, "wait": 6, "cuisine": "Korean", "image": "/frontend/images/jsec/mongch.png", "desc": "Korean comfort food."},
    {"id": 7, "name": "Hoi An", "node": "JSEC", "price": 130, "rating": 4.4, "wait": 6, "cuisine": "Vietnamese", "image": "/frontend/images/jsec/hoian.png", "desc": "Vietnamese bowls & banh mi."},
    {"id": 8, "name": "Ondo", "node": "JSEC", "price": 160, "rating": 4.6, "wait": 8, "cuisine": "Japanese", "image": "/frontend/images/jsec/ondo.png", "desc": "Donburi and Japanese meals."},
    {"id": 9, "name": "Nom Nom", "node": "JSEC", "price": 95, "rating": 4.1, "wait": 4, "cuisine": "Snacks", "image": "/frontend/images/jsec/nomnom.png", "desc": "Budget friendly snacks."},
    {"id": 10, "name": "Blue Eagle Eatery", "node": "JSEC", "price": 120, "rating": 4.2, "wait": 7, "cuisine": "Filipino", "image": "/frontend/images/jsec/bee.png", "desc": "Filipino favorites."},
    {"id": 11, "name": "Hangkuk", "node": "JSEC", "price": 150, "rating": 4.5, "wait": 8, "cuisine": "Korean", "image": "/frontend/images/jsec/hangkok.png", "desc": "Authentic Korean meals."},
    {"id": 12, "name": "Bowl Boys", "node": "JSEC", "price": 130, "rating": 4.3, "wait": 6, "cuisine": "Rice Bowls", "image": "/frontend/images/jsec/bowlboys.png", "desc": "Rice bowls with different toppings."},
    {"id": 13, "name": "Tampai", "node": "JSEC", "price": 120, "rating": 4.2, "wait": 5, "cuisine": "Asian Fusion", "image": "/frontend/images/jsec/tampai.png", "desc": "Fusion comfort food."},

    # ================= GONZAGA =================
    {"id": 14, "name": "Jamaican Pattie Shop", "node": "Gonzaga", "price": 90, "rating": 4.5, "wait": 4, "cuisine": "Snacks", "image": "/frontend/images/gonz/jamaican.png", "desc": "Famous Jamaican patties."},
    {"id": 15, "name": "Day-Off", "node": "Gonzaga", "price": 130, "rating": 4.3, "wait": 6, "cuisine": "Cafe", "image": "/frontend/images/gonz/dayoff.png", "desc": "Drinks and light meals."},
    {"id": 16, "name": "Korean Stall", "node": "Gonzaga", "price": 140, "rating": 4.4, "wait": 7, "cuisine": "Korean", "image": "/frontend/images/gonz/korean.png", "desc": "Korean street meals."},
    {"id": 17, "name": "Good Taste", "node": "Gonzaga", "price": 110, "rating": 4.1, "wait": 5, "cuisine": "Filipino", "image": "/frontend/images/gonz/goodtaste.png", "desc": "Affordable Filipino food."},
    {"id": 18, "name": "Bento Stall", "node": "Gonzaga", "price": 140, "rating": 4.3, "wait": 6, "cuisine": "Japanese", "image": "/frontend/images/gonz/bento.png", "desc": "Japanese bento boxes."},
    {"id": 19, "name": "Pasta & Chicken", "node": "Gonzaga", "price": 150, "rating": 4.4, "wait": 8, "cuisine": "Western", "image": "/frontend/images/gonz/pasta.png", "desc": "Pasta and fried chicken meals."},
    {"id": 20, "name": "Potato Corner", "node": "Gonzaga", "price": 85, "rating": 4.7, "wait": 3, "cuisine": "Snacks", "image": "/frontend/images/gonz/potato.png", "desc": "Flavored fries."},
    {"id": 21, "name": "Juizi Juice", "node": "Gonzaga", "price": 90, "rating": 4.2, "wait": 4, "cuisine": "Drinks", "image": "/frontend/images/gonz/juice.png", "desc": "Fresh fruit juices."},
    {"id": 22, "name": "Yogurt Stall", "node": "Gonzaga", "price": 100, "rating": 4.1, "wait": 3, "cuisine": "Dessert", "image": "/frontend/images/gonz/yogurt.png", "desc": "Frozen yogurt station."},
    {"id": 23, "name": "Burger Stall", "node": "GonzUp", "price": 120, "rating": 4.2, "wait": 6, "cuisine": "Fast Food", "image": "/frontend/images/gonzup/burger.png", "desc": "Classic burgers."},
    {"id": 24, "name": "Siomai Stall", "node": "GonzUp", "price": 70, "rating": 4.3, "wait": 3, "cuisine": "Snacks", "image": "/frontend/images/gonzup/siomai.png", "desc": "Steamed siomai."},
    {"id": 25, "name": "Kernels Curry", "node": "GonzUp", "price": 140, "rating": 4.5, "wait": 7, "cuisine": "Indian", "image": "/frontend/images/gonzup/curry.png", "desc": "Indian curry meals."},
    {"id": 26, "name": "Lasagna Stall", "node": "GonzUp", "price": 150, "rating": 4.4, "wait": 7, "cuisine": "Western", "image": "/frontend/images/gonzup/lasagna.png", "desc": "Baked lasagna."},
    {"id": 27, "name": "Shawarma Stall", "node": "GonzUp", "price": 90, "rating": 4.3, "wait": 4, "cuisine": "Middle Eastern", "image": "/frontend/images/gonzup/shawarma.png", "desc": "Shawarma wraps."},
    {"id": 28, "name": "Yogurt Ulet", "node": "GonzUp", "price": 85, "rating": 4.2, "wait": 3, "cuisine": "Dessert", "image": "/frontend/images/gonzup/yogurt2.png", "desc": "Budget yogurt cups."},
    {"id": 29, "name": "Korean Corndog", "node": "GonzUp", "price": 110, "rating": 4.5, "wait": 5, "cuisine": "Korean", "image": "/frontend/images/gonzup/corndog.png", "desc": "Korean style corndogs."},
    {"id": 30, "name": "Cafe Gonz", "node": "GonzUp", "price": 130, "rating": 4.1, "wait": 6, "cuisine": "Cafe", "image": "/frontend/images/gonzup/cafe.png", "desc": "Coffee and drinks."},
    {"id": 31, "name": "2Gonz", "node": "GonzUp", "price": 100, "rating": 4.0, "wait": 5, "cuisine": "Filipino", "image": "/frontend/images/gonzup/2gonz.png", "desc": "Filipino carinderia meals."},
    {"id": 32, "name": "Ate Rica’s", "node": "GonzUp", "price": 90, "rating": 4.4, "wait": 4, "cuisine": "Filipino", "image": "/frontend/images/gonzup/aterica.png", "desc": "Silog meals."},

    # ================= New Rizal =================
    {"id": 33, "name": "Silingan", "node": "New Rizal Library", "price": 130, "rating": 4.6, "wait": 7, "cuisine": "Filipino", "image": "/frontend/images/New Rizal Library/Silingan.png", "desc": "Filipino cafeteria food."},
    {"id": 34, "name": "Hunger Buster", "node": "New Rizal Library", "price": 120, "rating": 4.3, "wait": 6, "cuisine": "Western", "image": "/frontend/images/New Rizal Library/hungerbuster.png", "desc": "Hearty meals and combos."},

    # ================= DORM =================
    {"id": 35, "name": "Ebai's", "node": "Dorm", "price": 100, "rating": 4.2, "wait": 5, "cuisine": "Filipino", "image": "/frontend/images/dorm/ebais.png", "desc": "Student budget meals."},
    {"id": 36, "name": "IRH Cafeteria", "node": "Dorm", "price": 110, "rating": 4.1, "wait": 6, "cuisine": "Filipino", "image": "/frontend/images/dorm/irh.png", "desc": "Dormitory eats."}
]


# -----------------------
# Utilities
# -----------------------
def dijkstra(start_node):
    dist = {n: float('inf') for n in NODES}
    dist[start_node] = 0
    pq = [(0, start_node)]
    while pq:
        d, node = heapq.heappop(pq)
        if d > dist[node]:
            continue
        for neigh, w in GRAPH.get(node, []):
            nd = d + w
            if nd < dist[neigh]:
                dist[neigh] = nd
                heapq.heappush(pq, (nd, neigh))
    return dist

def score_stall(stall, d_from_user, weights=None):
    if weights is None:
        weights = {"rating": 0.5, "price": 0.2, "wait": 0.1, "distance": 0.2}
    rating_score = (stall["rating"] - 1) / 4.0
    max_price = max(s["price"] for s in STALLS) or 1
    max_wait = max(s["wait"] for s in STALLS) or 1
    max_dist = max(d_from_user.values()) or 1
    price_score = 1.0 - (stall["price"] / max_price)
    wait_score = 1.0 - (stall["wait"] / max_wait)
    dist_score = 1.0 - (d_from_user.get(stall["node"], max_dist) / max_dist)
    return (weights["rating"] * rating_score +
            weights["price"] * price_score +
            weights["wait"] * wait_score +
            weights["distance"] * dist_score)

def dijkstra_path(start, end):
    dist = {n: float('inf') for n in NODES}
    prev = {n: None for n in NODES}
    dist[start] = 0

    pq = [(0, start)]

    while pq:
        d, node = heapq.heappop(pq)

        if node == end:
            break

        for neigh, w in GRAPH[node]:
            nd = d + w
            if nd < dist[neigh]:
                dist[neigh] = nd
                prev[neigh] = node
                heapq.heappush(pq, (nd, neigh))

    # reconstruct path
    path = []
    cur = end
    while cur is not None:
        path.append(cur)
        cur = prev[cur]

    path.reverse()

    return path, dist[end]


# -----------------------
# API endpoints
# -----------------------
@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/stalls', methods=['GET'])
def get_stalls():
    return jsonify(STALLS)

@app.route('/recommend', methods=['GET'])
def recommend():
    origin = request.args.get('origin', default='Gate')
    cuisine = request.args.get('cuisine', '').strip().lower()
    max_price = request.args.get('max_price', type=float)
    limit = request.args.get('limit', type=int, default=10)

    if origin not in NODES:
        return jsonify({"error": "origin not found", "nodes": list(NODES.keys())}), 400

    dists = dijkstra(origin)

    candidates = STALLS
    if cuisine:
        filtered = [s for s in candidates if cuisine in s['cuisine'].lower()]
        if filtered:
            candidates = filtered
    if max_price is not None:
        filtered = [s for s in candidates if s['price'] <= max_price]
        if filtered:
            candidates = filtered

    scored = []
    for s in candidates:
        sc = score_stall(s, dists)
        scored.append((sc, dists.get(s['node'], float('inf')), s))

    scored.sort(key=lambda x: (-x[0], x[1]))

    results = []
    for score_val, dist_val, stall in scored[:limit]:
        out = stall.copy()
        out["distance"] = dist_val
        out["score"] = round(score_val, 4)
        results.append(out)
    return jsonify(results)

@app.route('/route', methods=['GET'])
def get_route():
    start = request.args.get("start")
    end = request.args.get("end")

    if start not in NODES or end not in NODES:
        return jsonify({"error": "Invalid start or end node"}), 400

    path, distance = dijkstra_path(start, end)

    return jsonify({
        "start": start,
        "end": end,
        "path": path,
        "distance": distance
    })

@app.route('/frontend/<path:path>')
def serve_frontend(path):
    return send_from_directory(FRONTEND_DIR, path)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)


