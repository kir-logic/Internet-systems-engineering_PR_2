from sqlalchemy import func
from flask import Blueprint, render_template
from .extensions import db
from .models import Customer, Product, Order, Category, SubCategory, State

main = Blueprint('main', __name__)


@main.route('/')
def index():
    data = db.session.query(Customer.id, Customer.name).all()

    return render_template(
        'index.html',
        title='Список покупателей (customers)',
        head=['ID', 'Name'],
        body=data
    )


@main.route('/q1')
def query1():
    q1 = (
        db.session.query(Customer.name, Product.name, Order.order_date)
        .join(Order, Customer.id == Order.customer_id)
        .join(Product, Product.id == Order.product_id)
        .filter(Product.name.ilike('%Chair%'))
        .order_by(Order.order_date.desc())
    )

    return render_template(
        'index.html',
        title='Запрос 1: Покупатели, которые купили chairs (стулья)',
        head=['Customer Name', 'Product Name', 'Order Date'],
        body=q1.all()
    )


from sqlalchemy import func

@main.route('/q2')
def query2():
    q2 = (
        db.session.query(
            Product.name,
            Order.sale,
            Order.discount,
            (Order.sale * (1 - Order.discount)).label("sales_discount")
        )
        .join(Order, Product.id == Order.product_id)
    )

    return render_template(
        'index.html',
        title='Запрос 2: Продажи со скидкой',
        head=['Product Name', 'Sales', 'Discount', 'Sales Discount'],
        body=q2.all()
    )


@main.route('/q3')
def query3():
    q3 = (
        db.session.query(
            Category.name,
            func.count(Product.id).label('Products Count'),
            func.max(Product.name).label('Max Product Name')
        )
        .join(SubCategory, Category.id == SubCategory.category_id)
        .join(Product, SubCategory.id == Product.subcategory_id)
        .group_by(Category.name)
    )

    return render_template(
        'index.html',
        title='Запрос 3: Статистика по категориям товаров',
        head=['Category', 'Products Count', 'Max Product Name'],
        body=q3.all()
    )


@main.route('/q4')
def query4():
    q4 = (
        db.session.query(
            State.name,
            func.count(Product.id).label('Products Count')
        )
        .join(Product, State.id == Product.state_id)
        .group_by(State.name)
        .having(func.count(Product.id) > 8)
    )

    return render_template(
        'index.html',
        title='Запрос 4: Штаты, в которые заказли более 5 раз',
        head=['State', 'Products Count'],
        body=q4.all()
    )


@main.route('/q5')
def query5():
    subq = (
        db.session.query(
            Order.product_id,
            func.count(Order.id).label('order_count')
        )
        .group_by(Order.product_id)
        .having(func.count(Order.id) > 1)
        .subquery()
    )

    q5 = (
        db.session.query(
            Product.name,
            subq.c.order_count
        )
        .join(subq, Product.id == subq.c.product_id)
        .order_by(subq.c.order_count.desc())
    )

    return render_template(
        'index.html',
        title='Запрос 5: Товары, купленные более одного раза',
        head=['Product Name', 'Order Count'],
        body=q5.all()
    )

