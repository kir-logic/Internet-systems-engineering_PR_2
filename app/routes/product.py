from flask import Blueprint, jsonify
from app.models.product import Product

product_bp = Blueprint('product', __name__)


@product_bp.route('/', methods=['GET'])
def get_products():
    products = Product.query.all()

    result = []
    for p in products:
        result.append({
            "id": p.id,
            "name": p.name,
            "subcategory_id": p.subcategory_id,
            "state_id": p.state_id
        })

    return jsonify(result), 200


@product_bp.route('/<string:id>', methods=['GET'])
def get_product(id):
    product = Product.query.get(id)

    if not product:
        return jsonify({"error": "Not found"}), 404

    return jsonify({
        "id": product.id,
        "name": product.name
    }), 200



