from app.extensions import db


class Order(db.Model):
    __tablename__ = 'orders'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    order_id = db.Column(db.String, nullable=False)
    order_date = db.Column(db.Date, nullable=False)

    customer_id = db.Column(db.String, db.ForeignKey('customer.id'))
    product_id = db.Column(db.String, db.ForeignKey('product.id'))

    sale = db.Column(db.Float, default=0)
    discount = db.Column(db.Float, default=0)

    customer = db.relationship('Customer', back_populates='orders')
    product = db.relationship('Product', back_populates='orders')