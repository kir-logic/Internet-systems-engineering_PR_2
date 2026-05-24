from app.models import Category
from app.extensions import ma, db


class CategorySchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Category
        load_instance = True
        sqla_session = db.session


category_schema = CategorySchema()
categories_schema = CategorySchema(many=True)