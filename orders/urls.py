from django.urls import path

from .views import (
    MedicineOrderListCreateView,
    MedicineOrderDetailView,
)

urlpatterns = [

    path(
        'orders/',
        MedicineOrderListCreateView.as_view(),
        name='orders'
    ),

    path(
        'orders/<int:pk>/',
        MedicineOrderDetailView.as_view(),
        name='order-detail'
    ),

]