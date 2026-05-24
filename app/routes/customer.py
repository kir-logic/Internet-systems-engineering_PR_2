from flask import Blueprint, jsonify, request
from sqlalchemy.exc import IntegrityError
from app.models.customer import Customer
from app.extensions import db, auth

customer_bp = Blueprint('customer', __name__)


@customer_bp.route('/', methods=['GET'])
def get_customers():
    customers = Customer.query.all()

    result = []
    for c in customers:
        result.append({
            "id": c.id,
            "name": c.name
        })

    return jsonify({
        "success": True,
        "customers": result
    }), 200


@customer_bp.route('/<string:id>', methods=['GET'])
def get_customer(id):
    customer = Customer.query.get(id)

    if not customer:
        return jsonify({
            "success": False,
            "error": "Customer not found"
        }), 404

    return jsonify({
        "success": True,
        "customer": {
            "id": customer.id,
            "name": customer.name
        }
    }), 200


@customer_bp.route('/', methods=['POST'])
@auth.login_required
def create_customer():
    data = request.json

    if not data:
        return jsonify({
            "success": False,
            "error": "Request body must be JSON"
        }), 400

    if 'id' not in data or 'name' not in data:
        return jsonify({
            "success": False,
            "error": "Fields 'id' and 'name' are required"
        }), 400

    customer = Customer(
        id=data['id'],
        name=data['name']
    )

    try:
        db.session.add(customer)
        db.session.commit()
        return jsonify({
            "success": True,
            "message": "Customer created",
            "customer": {
                "id": customer.id,
                "name": customer.name
            }
        }), 201

    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "success": False,
            "error": f"Customer with id '{data['id']}' already exists"
        }), 409


@customer_bp.route('/<string:id>', methods=['DELETE'])
@auth.login_required
def delete_customer(id):
    customer = Customer.query.get(id)

    if not customer:
        return jsonify({
            "success": False,
            "error": "Customer not found"
        }), 404

    db.session.delete(customer)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": f"Customer with id '{id}' deleted"
    }), 200