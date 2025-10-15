from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Customer, Reservation

class CustomerListView(ListView):
    model = Customer
    template_name = 'bookings/customer_list.html'
    context_object_name = 'customers'

class CustomerCreateView(CreateView):
    model = Customer
    fields = '__all__'
    template_name = 'bookings/customer_form.html'
    success_url = reverse_lazy('customer-list')
