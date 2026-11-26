
from django.urls import path
from . import views

urlpatterns = [
    path('', views.form_page, name='form_page'),
    path('submit/', views.submit_form, name='submit_form'),
]
