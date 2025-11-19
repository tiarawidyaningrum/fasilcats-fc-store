from django.urls import path
from . import views
from main.views import edit_product, delete_product, proxy_image, create_product_flutter

app_name = 'main'

urlpatterns = [
    path('', views.show_main, name='show_main'),

    # routing untuk form dan detail
    path('create-product/', views.create_product, name='create_product'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    
    path('edit-product/<int:id>', edit_product, name='edit_product'),
    path('delete-product/<int:id>', delete_product, name='delete_product'),

    # routing untuk authentication
    path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    
    # routing 4 fungsi data delivery
    path('xml/', views.show_xml, name='show_xml'),
    path('json/', views.show_json, name='show_json'),
    path('xml/<int:id>/', views.show_xml_by_id, name='show_xml_by_id'),
    path('json/<int:id>/', views.show_json_by_id, name='show_json_by_id'),

    # AJAX endpoints for products
    path('create-product-ajax/', views.add_product_ajax, name='add_product_ajax'),
    path('edit-product-ajax/<int:id>/', views.edit_product_ajax, name='edit_product_ajax'),
    path('delete-product-ajax/<int:id>/', views.delete_product_ajax, name='delete_product_ajax'),
    
    # AJAX endpoints for authentication
    path('register-ajax/', views.register_ajax, name='register_ajax'),
    path('login-ajax/', views.login_ajax, name='login_ajax'),

    path('proxy-image/', proxy_image, name='proxy_image'),
    path('create-flutter/', create_product_flutter, name='create_product_flutter'),
]