from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from products.views import home, ProductViewSet
 
router = DefaultRouter()
router.register("products", ProductViewSet)
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home),
    path("api/", include(router.urls)),
]

