from django.contrib import admin

from .models import Project, Sample

admin.site.register(Project)


@admin.register(Sample)
class SampleAdmin(admin.ModelAdmin):
    list_display = ["code", "project", "status", "created_at"]
    list_filter = ["status", "project"]
    search_fields = ["code"]
