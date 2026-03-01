from django.contrib import admin
from django.urls import path
from core.views import home, business_detail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('business/<int:business_id>/', business_detail, name='business_detail'),
]