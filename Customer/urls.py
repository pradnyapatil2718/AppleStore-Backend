from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenRefreshView
urlpatterns = [
    path('customer/', views.customer_list),
    path('customer/<int:id>/', views.customer_detail),
    path('customer-login/', views.customer_login),
    path('token/refresh/', TokenRefreshView.as_view()),
]