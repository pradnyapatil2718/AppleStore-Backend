from django.urls import path
from . import views

urlpatterns = [
    path('payment/<int:flag>/', views.payment_list),
    path('payment/<int:id>/<int:flag>/', views.payment_detail),
]