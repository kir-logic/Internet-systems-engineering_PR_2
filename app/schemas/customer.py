from app.models import Customer
from app.extensions import ma, db


class CustomerSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Customer
        load_instance = True
        sqla_session = db.session


customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)