from django.urls import path
from . import views
from .views import InfoCreateView

urlpatterns = [
    path('dashboard/', views.index, name="dashboard-index"),
    path('staff/', views.staff, name="dashboard-staff"),
    path('product/', views.product, name="dashboard-product"),
    path('order/', views.order, name="dashboard-order"),
    path('product/delete/<int:pk>', views.product_delete, name="dashboard-product-delete"),
    path('product/update/<int:pk>', views.product_update, name="dashboard-product-update"),
    path('staff/detail/<int:pk>/', views.staff_detail, name="dashboard-staff-detail"),
    path('staff/delete/<int:pk>/', views.staff_delete, name="dashboard-staff-delete"),
    path('general-info/', views.info, name="info"),
    path('general-info/update/<int:pk>', views.info_update, name="info-update"),
    path('general-info/delete/<int:pk>', views.info_delete, name="info-delete"),
]