from marshmallow import fields
from app.extensions import ma


class AllProductsSchema(ma.Schema):
    id = fields.Str(required=True)
    name = fields.Str(required=True)
    category = fields.Str(required=True)
    subcategory = fields.Str(required=True)
    state = fields.Str(required=True)


class StatsSchema(ma.Schema):
    id = fields.Int(required=False)
    name = fields.Str(required=True)
    avg_sale = fields.Float(required=True)
    max_sale = fields.Float(required=True)
    min_sale = fields.Float(required=True)


class ProductStatsSchema(ma.Schema):
    id = fields.Str(required=True)
    name = fields.Str(required=True)
    avg_sale = fields.Float(required=True)
    max_sale = fields.Float(required=True)
    min_sale = fields.Float(required=True)


all_products_schema = AllProductsSchema(many=True)
stats_schema = StatsSchema(many=True)
product_stats_schema = ProductStatsSchema(many=True)