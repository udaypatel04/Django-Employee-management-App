from django.contrib import admin
from django.urls import include, path
from .views import *

urlpatterns = [
    path('',emp_home,name='emp_home'),
    path('emp_add/',emp_add,name='emp_add'),
    path('emp_detail/<int:id>/',emp_detail,name='emp_detail'),
    path('emp_edit/<int:id>/',emp_edit,name='emp_edit'),
    path('emp_delete/<int:id>/',emp_delete,name='emp_delete'),
    path('employees/search/',emp_search,name="emp_search")
]
