from django.urls import path
from .views import CustomerListView, CustomerCreateView

urlpatterns = [
    path('customers/', CustomerListView.as_view(), name='customer-list'),
    path('customers/new/', CustomerCreateView.as_view(), name='customer-create'),
]
