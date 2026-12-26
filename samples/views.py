from django.views.generic import ListView
from rest_framework import viewsets

from .models import Sample
from .serializers import SampleSerializer


class SampleListView(ListView):
    queryset = Sample.objects.select_related("project")
    template_name = "samples/sample_list.html"
    context_object_name = "samples"


class SampleViewSet(viewsets.ModelViewSet):
    queryset = Sample.objects.select_related("project")
    serializer_class = SampleSerializer
