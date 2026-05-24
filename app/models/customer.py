from app.extensions import db


class Customer(db.Model):
    __tablename__ = 'customer'

    id = db.Column(db.String, primary_key=True)
    name = db.Column(db.String, nullable=False)

    orders = db.relationship('Order', back_populates='customer')