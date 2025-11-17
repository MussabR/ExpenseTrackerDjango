from django.urls import include, path
from core.views import *

urlpatterns = [
    path('list-expense/', list_expense, name='list_expenses_view'),
    path('add-expense', add_expense, name='add_expense'),
    path('edit-expense/<int:expense_id>', edit_expense, name='edit_expense'),
    path('delete-expense/<int:expense_id>', delete_expense, name='delete_expense'),
]