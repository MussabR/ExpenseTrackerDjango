from django.contrib import admin

# Register your models here.
from django.contrib import admin

# Register your models here.
from django.contrib import admin
from core.models import Expense

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('name','amount','created_at','updated_at')
    search_fields = ('name',)
    list_filter = ('name',)
    list_per_page = 25
