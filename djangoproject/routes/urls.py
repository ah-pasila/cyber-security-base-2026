from django.urls import path

from .views import homePageView

urlpatterns = [
    path('', homePageView, name='home'),
#    path("<int:id>/", routeinfoView, name='routeinfo'),
]