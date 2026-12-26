from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from samples.views import SampleListView, SampleViewSet

router = DefaultRouter()
router.register("samples", SampleViewSet)

urlpatterns = [
    path("", SampleListView.as_view(), name="sample-list"),
    path("api/", include(router.urls)),
    path("admin/", admin.site.urls),
]
