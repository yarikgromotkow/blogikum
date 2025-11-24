from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),  # blog URLs на корневом уровне
    path('pages/', include('pages.urls')),
]