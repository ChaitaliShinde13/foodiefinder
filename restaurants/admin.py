from django.contrib import admin
from .models import Restaurant, MenuItem


class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'location', 'image')  # ❌ latitude, longitude काढले
    exclude = ('owner',)

    def save_model(self, request, obj, form, change):
        if not obj.owner:
            obj.owner = request.user
        super().save_model(request, obj, form, change)


class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant')

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(restaurant__owner=request.user)

    def save_model(self, request, obj, form, change):
        if not obj.restaurant.owner:
            obj.restaurant.owner = request.user
            obj.restaurant.save()
        super().save_model(request, obj, form, change)


admin.site.register(Restaurant, RestaurantAdmin)
admin.site.register(MenuItem, MenuItemAdmin)
