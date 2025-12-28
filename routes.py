from flask import Blueprint, request, jsonify
from models import User, FoodItem, Order
from database import db

routes = Blueprint("routes", __name__)

@routes.route("/users", methods=["POST"])
def create_user():
    data = request.json
    user = User(name=data["name"], email=data["email"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User created"})

@routes.route("/foods", methods=["POST"])
def add_food():
    data = request.json
    food = FoodItem(name=data["name"], price=data["price"])
    db.session.add(food)
    db.session.commit()
    return jsonify({"message": "Food added"})

@routes.route("/orders", methods=["POST"])
def place_order():
    data = request.json
    order = Order(
        user_id=data["user_id"],
        food_item=data["food_item"]
    )
    db.session.add(order)
    db.session.commit()
    return jsonify({"message": "Order placed"})
