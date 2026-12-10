from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'equipment', 'priority', 'status', 'created_at']
    list_filter = ['status', 'priority']
    search_fields = ['title', 'equipment', 'description']
    readonly_fields = ['created_at']
