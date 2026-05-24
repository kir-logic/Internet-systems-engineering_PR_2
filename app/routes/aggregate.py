from flask import Blueprint, jsonify
from app.models.aggregate import (
    get_all_products,
    get_stats_by_category,
    get_stats_by_state,
    get_stats_by_product
)
from app.schemas.aggregate import all_products_schema, stats_schema, product_stats_schema

aggregate_bp = Blueprint('aggregate', __name__)


@aggregate_bp.route('/all-products/', methods=['GET'])
def all_products():
    results = get_all_products()
    return jsonify({
        "success": True,
        "products": all_products_schema.dump(results)
    }), 200


@aggregate_bp.route('/category/', methods=['GET'])
def stats_category():
    results = get_stats_by_category()
    return jsonify({
        "success": True,
        "stat": stats_schema.dump(results)
    }), 200


@aggregate_bp.route('/state/', methods=['GET'])
def stats_state():
    results = get_stats_by_state()
    return jsonify({
        "success": True,
        "stat": stats_schema.dump(results)
    }), 200


@aggregate_bp.route('/product/', methods=['GET'])
def stats_product():
    results = get_stats_by_product()
    return jsonify({
        "success": True,
        "stat": product_stats_schema.dump(results)
    }), 200