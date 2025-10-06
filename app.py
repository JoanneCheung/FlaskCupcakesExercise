from flask import Flask, jsonify, request
from models import db, connect_db, Cupcake, DEFAULT_IMAGE

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql:///cupcakes'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_ECHO'] = True

connect_db(app)
with app.app_context():
    db.create_all()


@app.route("/api/cupcakes")
def list_cupcakes():
    cupcakes = Cupcake.query.all()
    serialized = [c.serialize() for c in cupcakes]
    return jsonify(cupcakes=serialized)

@app.route("/api/cupcakes/<int:cupcake_id>")
def get_cupcake(cupcake_id):
    cupcake = Cupcake.query.get_or_404(cupcake_id)
    return jsonify(cupcake=cupcake.serialize())

@app.route("/api/cupcakes", methods=["POST"])
def create_cupcake():
    data = request.json or request.get_json() or request.form

    flavor = data.get("flavor")
    size = data.get("size")
    rating = data.get("rating")
    image = data.get("image") or DEFAULT_IMAGE

    if flavor is None or size is None or rating is None:
        return (jsonify({"error": "flavor, size and rating required"}), 400)

    try:
        rating = float(rating)
    except Exception:
        return (jsonify({"error": "rating must be a float"}), 400)

    cupcake = Cupcake(flavor=flavor, size=size, rating=rating, image=image)
    db.session.add(cupcake)
    db.session.commit()

    return (jsonify(cupcake=cupcake.serialize()), 201)

@app.route("/")
def home_page():
    return "<h1>Welcome to the Cupcakes API 🍰</h1><p>Go to <a href='/api/cupcakes'>/api/cupcakes</a> to view cupcakes.</p>"
