from app.models import SubCategory
from app.extensions import ma, db
from app.schemas.category import CategorySchema


class SubCategorySchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = SubCategory
        load_instance = True
        sqla_session = db.session

    category = ma.Nested(CategorySchema(), dump_only=True)


subcategory_schema = SubCategorySchema()
subcategories_schema = SubCategorySchema(many=True)