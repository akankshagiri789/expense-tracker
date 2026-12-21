
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Sum

from .forms import RegisterForm, ExpenseForm
from .models import Expense


# User Registration
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(
        request,
        'expenses/register.html',
        {'form': form}
    )


# View Expenses with Filters and Chart Data
@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user)

    # Category Filter
    category = request.GET.get('category')
    if category:
        expenses = expenses.filter(category=category)

    # Month Filter
    month = request.GET.get('month')
    if month:
        try:
            year, month_number = month.split('-')
            expenses = expenses.filter(
                date__year=year,
                date__month=month_number
            )
        except ValueError:
            pass

    categories = Expense.objects.filter(
        user=request.user
    ).values_list('category', flat=True).distinct()

    # Calculate Category-wise Expense Total
    category_totals = Expense.objects.filter(
        user=request.user
    ).values('category').annotate(
        total=Sum('amount')
    )

    return render(
        request,
        'expenses/expense_list.html',
        {
            'expenses': expenses,
            'categories': categories,
            'category_totals': category_totals
        }
    )


# Add Expense
@login_required
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm()

    return render(
        request,
        'expenses/add_expense.html',
        {'form': form}
    )


# Edit Expense
@login_required
def edit_expense(request, pk):
    expense = get_object_or_404(
        Expense,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)

    return render(
        request,
        'expenses/edit_expense.html',
        {'form': form}
    )


# Delete Expense
@login_required
def delete_expense(request, pk):
    expense = get_object_or_404(
        Expense,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        expense.delete()
        return redirect('expense_list')

    return render(
        request,
        'expenses/delete_expense.html',
        {'expense': expense}
    )


# Expense JSON API
@login_required
def expense_api(request):
    expenses = Expense.objects.filter(user=request.user)

    data = []

    for expense in expenses:
        data.append({
            'id': expense.id,
            'title': expense.title,
            'amount': str(expense.amount),
            'category': expense.category,
            'date': expense.date.strftime('%Y-%m-%d'),
            'description': expense.description
        })

    return JsonResponse(data, safe=False)
