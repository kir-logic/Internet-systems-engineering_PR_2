from flask import Blueprint, jsonify, request
from marshmallow import ValidationError

from app.extensions import db, auth
from app.models import Order
from app.schemas.order import order_schema, orders_schema

order_bp = Blueprint('order', __name__)


@order_bp.route('/', methods=['GET'])
def get_orders():
    orders = Order.query.all()
    return jsonify({
        "success": True,
        "orders": orders_schema.dump(orders)
    }), 200


@order_bp.route('/<int:id>', methods=['GET'])
def get_one_order(id):
    order = Order.query.get(id)

    if not order:
        return jsonify({
            "success": False,
            "error": "Order not found"
        }), 404

    return jsonify({
        "success": True,
        "order": order_schema.dump(order)
    }), 200


@order_bp.route('/', methods=['POST'])
@auth.login_required
def create_order():
    try:
        data = request.get_json()
        if not data:
            return jsonify({
                "success": False,
                "error": "Request body must be JSON"
            }), 400

        order = order_schema.load(data, session=db.session)

        db.session.add(order)
        db.session.commit()

        return jsonify({
            "success": True,
            "order": order_schema.dump(order)
        }), 201

    except ValidationError as err:
        db.session.rollback()
        return jsonify({
            "success": False,
            "errors": err.messages
        }), 400

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@order_bp.route('/<int:id>', methods=['PUT'])
@auth.login_required
def update_order(id):
    order = Order.query.get(id)

    if not order:
        return jsonify({
            "success": False,
            "error": "Order not found"
        }), 404

    try:
        data = request.get_json()
        if not data:
            return jsonify({
                "success": False,
                "error": "Request body must be JSON"
            }), 400

        validated_data = order_schema.load(data, session=db.session)

        order.order_id = validated_data.order_id
        order.order_date = validated_data.order_date
        order.customer_id = validated_data.customer_id
        order.product_id = validated_data.product_id
        order.sale = validated_data.sale
        order.discount = validated_data.discount

        db.session.commit()

        return jsonify({
            "success": True,
            "order": order_schema.dump(order)
        }), 200

    except ValidationError as err:
        db.session.rollback()
        return jsonify({
            "success": False,
            "errors": err.messages
        }), 400

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@order_bp.route('/<int:id>', methods=['DELETE'])
@auth.login_required
def delete_order(id):
    order = Order.query.get(id)

    if not order:
        return jsonify({
            "success": False,
            "error": "Order not found"
        }), 404

    try:
        db.session.delete(order)
        db.session.commit()

        return jsonify({
            "success": True,
            "message": f"Order with id={id} deleted"
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500