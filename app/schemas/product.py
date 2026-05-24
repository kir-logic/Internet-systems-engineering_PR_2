from app.models import Product
from app.extensions import ma, db
from app.schemas.subcategory import SubCategorySchema
from app.schemas.state import StateSchema


class ProductSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product
        load_instance = True
        sqla_session = db.session

    subcategory_id = ma.auto_field()
    state_id = ma.auto_field()

    subcategory = ma.Nested(SubCategorySchema(), dump_only=True)
    state = ma.Nested(StateSchema(), dump_only=True)


product_schema = ProductSchema()
products_schema = ProductSchema(many=True)