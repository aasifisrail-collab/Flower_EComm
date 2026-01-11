from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    AddToCartView,
    CartView,
    RemoveCartItemView,
    PlaceOrderView,
    MyOrdersView
)

urlpatterns = [
    path("", ProductListView.as_view()),
    path("<int:pk>/", ProductDetailView.as_view()),

    # CART
    path("cart/add/", AddToCartView.as_view()),
    path("cart/", CartView.as_view()),
    path("cart/remove/", RemoveCartItemView.as_view()),
    path("order/place/", PlaceOrderView.as_view()),
    path("orders/", MyOrdersView.as_view()),

]
