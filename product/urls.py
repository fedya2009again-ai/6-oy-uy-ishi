from django.urls import path
from .views import all_product, one_product, books_by_category


urlpatterns = [
    path('', all_product, name='all_product'),
    path('detail/<int:product_id>/', one_product, name='detail'),
    path('category/<int:category_id>/', books_by_category, name='books_by_category')
]




















