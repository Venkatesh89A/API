# =========================
# URL Utilities
# =========================
from django.urls import path, include

# =========================
# Import Views
# =========================
from . import views
from .views import (
    StudentAPIViews,
    StudentDetailsAPIViews,
    StudentListAPI,
    StudentRetrieveAPI,
    StudentModelAPI,
    Register
)

# =========================
# JWT Authentication Views
# =========================
from rest_framework_simplejwt.views import TokenObtainPairView

# =========================
# Router for ViewSets
# =========================
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('stud', StudentModelAPI)

# =========================
# Application URLs
# =========================
urlpatterns = [
    path('', views.moon),

    path('student/', StudentListAPI.as_view()),
    path('student/<int:pk>/', StudentRetrieveAPI.as_view()),

    path('login/', TokenObtainPairView.as_view()),
    path('register/', Register.as_view()),

    path('', include(router.urls)),
]