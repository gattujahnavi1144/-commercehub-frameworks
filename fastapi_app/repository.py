from sqlalchemy import select

from models import Product


class ProductRepository:
    def __init__(self, db):
        self.db = db

    def get_all(self):
        return self.db.scalars(select(Product).order_by(Product.id)).all()

    def get_by_id(self, product_id):
        return self.db.get(Product, product_id)

    def create(self, data):
        product = Product(**data)
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def update(self, product, changes):
        for key, value in changes.items():
            setattr(product, key, value)
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete(self, product):
        self.db.delete(product)
        self.db.commit()