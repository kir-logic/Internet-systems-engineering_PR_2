from app.models import Order
from app.extensions import ma, db
from app.schemas.customer import CustomerSchema
from app.schemas.product import ProductSchema


class OrderSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Order
        load_instance = True
        sqla_session = db.session

    customer_id = ma.auto_field()
    product_id = ma.auto_field()

    customer = ma.Nested(CustomerSchema(), dump_only=True)
    product = ma.Nested(ProductSchema(), dump_only=True)


order_schema = OrderSchema()
orders_schema = OrderSchema(many=True)