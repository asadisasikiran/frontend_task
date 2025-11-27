from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TaskViewSet,
    signup,
    login,
    get_profile,
    update_profile
)

router = DefaultRouter()
router.register("tasks", TaskViewSet, basename="tasks")

urlpatterns = [
    path("", include(router.urls)),

    # Auth
    path("signup/", signup, name="signup"),
    path("login/", login, name="login"),

    # Profile
    path("profile/", get_profile, name="get_profile"),
    path("profile/update/", update_profile, name="update_profile"),
]
