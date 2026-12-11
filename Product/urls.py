from django.urls import path
from . import views
urlpatterns = [
    path('product/',views.Product_list),
    path('product/<int:id>/<int:flag>/',views.Product_detail),
]