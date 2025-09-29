from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_image, name='upload_image'),
    path('swap/<int:image_id>/', views.swap_shirt, name='swap_shirt'),
    path('download/', views.download_result, name='download_result'),
]