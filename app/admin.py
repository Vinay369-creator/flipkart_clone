from django.contrib import admin

# Register your models here.
from .models import *
admin.site.register(CustomUser)
admin.site.register(Choice)
admin.site.register(Product)
admin.site.register(UserList)
admin.site.register(DeliveryAddress)
admin.site.register(UserSearch)
# admin.site.register(UserSearch)