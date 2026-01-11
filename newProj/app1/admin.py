from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import BookingModel, IncidentModel, EquipmentModel



# EQUIPMENT ADMIN
#THIS WILL ALLOW ADMIN TO UPDATE THE CONDITION OF EQUIPMENT
@admin.register(EquipmentModel)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = (
        'equipment_id',
        'equipment_type',
        'equipment_condition',
        'equipment_wearfactor',
    )
    list_filter = (
        'equipment_type',
        'equipment_condition',
        'equipment_wearfactor',
    )
    search_fields = ('equipment_type',)



# INCIDENT ADMIN
# THIS ALLOWS ADMIN TO REPORT INCIDENTS 
@admin.register(IncidentModel)
class IncidentAdmin(admin.ModelAdmin):
    list_display = (
        'incident_id',
        'incident_date',
        'incident_severity',
        'action_taken',
    )
    list_filter = (
        'incident_severity',
        'action_taken',
        'incident_date',
    )
    search_fields = ('incident_description',)
    date_hierarchy = 'incident_date'



# BOOKING ADMIN
# THIS ALLOWS ADMIN TO VIEW AND EDIT BOOKINGS MADE BY USERS
@admin.register(BookingModel)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'booking_id',
        'user',
        'activity',
        'booking_date',
        'booking_time',
        'group_size',
    )
    list_filter = (
        'activity',
        'booking_date',
        'user',
    )
    search_fields = (
        'booking_id',
        'user__username',
        'first_name',
        'last_name',
        'email',
    )



# CUSTOM USER ADMIN ACTION
# THIS ALLOWS ADMIN TO DELETE BOOKINGS FROM USERS
@admin.action(description="Delete all bookings for selected users")
def delete_user_bookings(modeladmin, request, queryset):
    for user in queryset:
        BookingModel.objects.filter(user=user).delete()


class CustomUserAdmin(UserAdmin):
    actions = UserAdmin.actions + (delete_user_bookings,)



admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
