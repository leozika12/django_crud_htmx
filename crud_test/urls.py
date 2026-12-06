from django.urls import path
from .views import CrudTestList

urlpatterns = [
    path('crud/test', CrudTestList.as_view(), name='crud_test'),
]