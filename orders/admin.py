from django.contrib import admin
from .models import Table, Drink, DrinkType, Order, Type

admin.site.register(Table)
admin.site.register(Drink)
admin.site.register(Type)
admin.site.register(DrinkType)
admin.site.register(Order)

