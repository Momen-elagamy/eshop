from django.contrib import admin
from .models import Ad

@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_date', 'end_date', 'clicks')
    list_filter = ('start_date', 'end_date')
    search_fields = ('title',)
