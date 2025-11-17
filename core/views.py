from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse,HttpResponseNotFound
from core.models import Expense
from core.forms import ExpenseForm
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='/accounts/login/')
def list_expense(request):
    # expenses = Expense.objects.all()
    if request.user.is_superuser:
        expenses = Expense.objects.all()
    else:
        expenses = Expense.objects.filter(user=request.user)
    context = {'expenses':expenses}
    return render(request,'core/list_expenses.html',context)
@login_required(login_url='/accounts/login/')
def delete_expense(request, expense_id):
    expense = Expense.objects.get(pk=expense_id)
    print(f'expense deleted: {expense_id} ')
    expense.delete()
    return redirect('list_expenses_view')
@login_required(login_url='/accounts/login/')
def add_expense(request):
    form_errors = None
    if request.method == 'POST':
        print("POST REQUEST")
        form = ExpenseForm(request.POST)

        if form.is_valid():
            print("form is valid")
            f=form.save(commit=True)
            f.user = request.user
            f.save()
            print("form is saved")
            return redirect('list_expenses_view')
        else:
            print(f"Error in form, {form.errors}")
            # form = HotelForm()
            context = {'form': form, 'form_errors': form.errors}
            # return render(request, 'core/add_expense.html', context)
    else:
        print("GET REQUEST called")
        form = ExpenseForm()
        context = {'form': form, 'form_errors': form.errors}
    return render(request, 'core/add_expense.html', context)
@login_required(login_url='/accounts/login/')
def edit_expense(request, expense_id):
    # hotel = Hotel.objects.get(pk=hotel_id)
    expense = get_object_or_404(Expense, pk=expense_id)
    print(f'Hotel: {expense} ')
    form_errors = None
    if request.method == 'POST':
        print(f'Hotel: {expense}')
        form = ExpenseForm(request.POST, instance=expense)
        print(f'form {form}')
        if form.is_valid():
            print("form is valid")
            form.save()
            return redirect('list_expenses_view')
        else:
            print(f"Error in form, {form.errors}")
        # If invalid, fall through to render the same form with errors
    else:
        form = ExpenseForm(instance=expense)
    context = {'form': form}
    return render(request, 'core/edit_expense.html', context)
