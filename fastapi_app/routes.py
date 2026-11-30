from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from repository import ProductRepository
from schemas import ProductCreate, ProductResponse, ProductUpdate
from service import ProductService

router = APIRouter(prefix="/products", tags=["Products"])


def get_product_service(db: Session = Depends(get_db)):
    return ProductService(ProductRepository(db))


@router.get("", response_model=list[ProductResponse])
def list_products(service: ProductService = Depends(get_product_service)):
    return service.list_products()


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int,
                service: ProductService = Depends(get_product_service)):
    return service.get_product(product_id)


@router.post("", response_model=ProductResponse, status_code=201)
def create_product(data: ProductCreate,
                   service: ProductService = Depends(get_product_service)):
    return service.create_product(data)


@router.patch("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, data: ProductUpdate,
                   service: ProductService = Depends(get_product_service)):
    return service.update_product(product_id, data)


@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int,
                   service: ProductService = Depends(get_product_service)):
    service.delete_product(product_id)