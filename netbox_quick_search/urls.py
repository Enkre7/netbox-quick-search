from django.urls import path
from . import views

urlpatterns = [
    path("search/<str:kind>/", views.search, name="search"),
]
