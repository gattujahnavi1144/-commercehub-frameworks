class ProductNotFoundError(Exception):
    pass


class InvalidProductError(Exception):
    pass


class ProductService:
    def __init__(self, repository):
        self.repository = repository

    def list_products(self):
        return self.repository.get_all()

    def get_product(self, product_id):
        product = self.repository.get_by_id(product_id)
        if product is None:
            raise ProductNotFoundError("Product not found")
        return product

    def create_product(self, data):
        return self.repository.create(data.model_dump())

    def update_product(self, product_id, data):
        product = self.get_product(product_id)
        changes = data.model_dump(exclude_unset=True)
        if any(value is None for value in changes.values()):
            raise InvalidProductError("Product fields cannot be null")
        return self.repository.update(product, changes)

    def delete_product(self, product_id):
        product = self.get_product(product_id)
        self.repository.delete(product)