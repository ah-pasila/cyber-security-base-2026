from django.urls import path

from .views import homePageView, addView, routeInfoView

urlpatterns = [
    path('', homePageView, name='home'),
    path('add/', addView, name='add'),
    path('<int:id>/', routeInfoView, name='routeinfo')
]