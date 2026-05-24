from app.extensions import db


class Product(db.Model):
    __tablename__ = 'product'

    id = db.Column(db.String, primary_key=True)
    name = db.Column(db.String, nullable=False)

    subcategory_id = db.Column(db.Integer, db.ForeignKey('subcategories.id'))
    state_id = db.Column(db.Integer, db.ForeignKey('state.id'))

    subcategory = db.relationship('SubCategory', back_populates='products')
    state = db.relationship('State', back_populates='products')

    orders = db.relationship('Order', back_populates='product')