from flask import Blueprint, request, jsonify
from models import db, Order, Product, User
from schemas import OrderSchema

orders_bp = Blueprint('orders', __name__)
order_schema = OrderSchema()
orders_schema = OrderSchema(many=True)

@orders_bp.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    user = User.query.get_or_404(data['user_id'])
    order = Order(user_id=user.id)
    db.session.add(order)
    db.session.commit()
    return order_schema.jsonify(order), 201

@orders_bp.route('/orders/<int:order_id>/add_product/<int:product_id>', methods=['PUT'])
def add_product(order_id, product_id):
    order = Order.query.get_or_404(order_id)
    product = Product.query.get_or_404(product_id)
    if product not in order.products:
        order.products.append(product)
        db.session.commit()
    return order_schema.jsonify(order)

@orders_bp.route('/orders/<int:order_id>/remove_product/<int:product_id>', methods=['DELETE'])
def remove_product(order_id, product_id):
    order = Order.query.get_or_404(order_id)
    product = Product.query.get_or_404(product_id)
    if product in order.products:
        order.products.remove(product)
        db.session.commit()
    return jsonify({"message": "Product removed from order"})

@orders_bp.route('/orders/user/<int:user_id>', methods=['GET'])
def get_orders_by_user(user_id):
    orders = Order.query.filter_by(user_id=user_id).all()
    return orders_schema.jsonify(orders)

@orders_bp.route('/orders/<int:order_id>/products', methods=['GET'])
def get_order_products(order_id):
    order = Order.query.get_or_404(order_id)
    return jsonify([
        {"id": p.id, "name": p.product_name, "price": p.price}
        for p in order.products
    ])
