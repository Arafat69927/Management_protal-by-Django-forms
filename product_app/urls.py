from django.urls import path 
from product_app.views import * 
urlpatterns = [
    path('',dashboard, name='dashboard'),
    path('signup_view',signup_view, name='signup_view'),
    path('login_view',login_view, name='login_view'),
    path('logout_view',logout_view, name='logout_view'),


    path('product', product, name='product'),
    path('add_product', add_product, name='add_product'),
    path('edit/<str:myid>', edit, name='edit'),
     path('delete/<str:myid>', delete, name='delete')
]