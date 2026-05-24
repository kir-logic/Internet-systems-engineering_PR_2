from sqlalchemy import func
from app.extensions import db
from app.models.product import Product
from app.models.category import Category
from app.models.subcategory import SubCategory
from app.models.state import State
from app.models.order import Order


def get_all_products():
    query = (
        db.session.query(
            Product.id,
            Product.name,
            Category.name.label("category"),
            SubCategory.name.label("subcategory"),
            State.name.label("state")
        )
        .select_from(Product)
        .join(SubCategory, Product.subcategory_id == SubCategory.id)
        .join(Category, SubCategory.category_id == Category.id)
        .join(State, Product.state_id == State.id)
    )

    results = query.all()
    keys = query.statement.columns.keys()

    return [dict(zip(keys, row)) for row in results]


def get_stats_by_category():
    query = (
        db.session.query(
            Category.id,
            Category.name,
            func.avg(Order.sale).label("avg_sale"),
            func.max(Order.sale).label("max_sale"),
            func.min(Order.sale).label("min_sale")
        )
        .select_from(Order)
        .join(Product, Order.product_id == Product.id)
        .join(SubCategory, Product.subcategory_id == SubCategory.id)
        .join(Category, SubCategory.category_id == Category.id)
        .group_by(Category.id, Category.name)
    )

    results = query.all()
    keys = query.statement.columns.keys()

    return [dict(zip(keys, row)) for row in results]


def get_stats_by_state():
    query = (
        db.session.query(
            State.id,
            State.name,
            func.avg(Order.sale).label("avg_sale"),
            func.max(Order.sale).label("max_sale"),
            func.min(Order.sale).label("min_sale")
        )
        .select_from(Order)
        .join(Product, Order.product_id == Product.id)
        .join(State, Product.state_id == State.id)
        .group_by(State.id, State.name)
    )

    results = query.all()
    keys = query.statement.columns.keys()

    return [dict(zip(keys, row)) for row in results]


def get_stats_by_product():
    query = (
        db.session.query(
            Product.id,
            Product.name,
            func.avg(Order.sale).label("avg_sale"),
            func.max(Order.sale).label("max_sale"),
            func.min(Order.sale).label("min_sale")
        )
        .select_from(Order)
        .join(Product, Order.product_id == Product.id)
        .group_by(Product.id, Product.name)
    )

    results = query.all()
    keys = query.statement.columns.keys()

    return [dict(zip(keys, row)) for row in results]