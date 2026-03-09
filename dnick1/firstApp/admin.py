from django.contrib import admin
from django.template.context_processors import request

from .models import Pilot, Airline, Flight
# Register your models here.

class PilotAdmin (admin.ModelAdmin):
    list_display = ("name", "surname", "rank")
    list_filter = ("hours_flight", "rank")
    search_fields = ("name", "hours_flight")
    ordering = ("-birth_year",)

    def has_delete_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return True

    def has_add_permission(self, request):
        return request.user.is_staff

    def save_model(self, request, obj, form, change):
        if obj.birth_year>2004:
            return
        super().save_model(request, obj, form, change)


   # readonly_fields = ("name", "surname")

class AirLineAdmin (admin.ModelAdmin):
    list_display = ("name", "year_made")
    fields = ["name"]


admin.site.register(Pilot, PilotAdmin)
admin.site.register(Airline, AirLineAdmin)
admin.site.register(Flight)