from django.shortcuts import render
from .models import CrudTest
from django.views.generic import ListView

class CrudTestList(ListView):
    model = CrudTest
    template_name = 'crud_test/listview.html'
    paginate_by = 10

    def get_queryset(self):
        q = super().get_queryset()
        for i in q:
            print(i.image)
        return q