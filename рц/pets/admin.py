from django.contrib import admin
from .models import Pet

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('id','name','type','owner','birth_date','created_at')
    search_fields = ('name','type','owner__email')
