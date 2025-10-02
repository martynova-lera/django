from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

# Импортируйте ваши представления только здесь, после стандартных импортов
from notes_app.views import NoteViewSet

# Создайте роутер и зарегистрируйте ваш ViewSet
router = DefaultRouter()
router.register(r'notes', NoteViewSet, basename='notes')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
]