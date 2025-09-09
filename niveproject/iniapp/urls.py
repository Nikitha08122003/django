from django.urls import path
from iniapp import views

urlpatterns=[
    path("happy/",views.yourfunction),
    path('html/',views.mydemo),
    path('mikki/',views.demo),
    path('forms/',views.formshow)
]