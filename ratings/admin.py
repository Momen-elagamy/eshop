from django.contrib import admin
from .models import Rating

@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('order', 'user', 'delivery_rating', 'product_rating', 'created_at')
    list_filter = ('delivery_rating', 'product_rating')
    search_fields = ('order__id', 'user__username')
