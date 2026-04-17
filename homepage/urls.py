from django.urls import path

from .views import HomePageView, AboutPageView, ContactMe

urlpatterns = [
    path('', HomePageView.as_view(), name='homepage'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('contact/', ContactMe.as_view(), name='contact'),

]