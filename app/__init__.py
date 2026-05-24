from flask import Flask
from .extensions import db, ma, auth
from config import Config
from .views import main
from .routes import order, customer, product, aggregate
# from . import models


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    ma.init_app(app)
    app.json.ensure_ascii = False

    app.register_blueprint(customer.customer_bp, url_prefix='/api/v1/customers')
    app.register_blueprint(product.product_bp, url_prefix='/api/v1/products')
    app.register_blueprint(order.order_bp, url_prefix='/api/v1/orders')
    app.register_blueprint(aggregate.aggregate_bp, url_prefix='/api/v1/aggregate')

    

    with app.app_context():
        db.create_all()

    return app


app = create_app()