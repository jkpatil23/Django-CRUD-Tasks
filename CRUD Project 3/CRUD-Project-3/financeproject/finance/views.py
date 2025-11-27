from django.shortcuts import render, redirect, get_object_or_404
from django.db import models
from .models import Transaction
from .forms import TransactionForm

def transaction_list(request):
    transactions = Transaction.objects.order_by('-date')
    income_total = Transaction.objects.filter(transaction_type='Income').aggregate(total=models.Sum('amount'))['total'] or 0
    expense_total = Transaction.objects.filter(transaction_type='Expense').aggregate(total=models.Sum('amount'))['total'] or 0
    balance = income_total - expense_total

    return render(request, 'finance/transaction_list.html', {
        'transactions': transactions,
        'income_total': income_total,
        'expense_total': expense_total,
        'balance': balance,
    })

def transaction_create(request):
    form = TransactionForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('transaction_list')
    return render(request, 'finance/transaction_form.html', {'form': form})

def transaction_update(request, id):
    transaction = get_object_or_404(Transaction, id=id)
    form = TransactionForm(request.POST or None, instance=transaction)
    if form.is_valid():
        form.save()
        return redirect('transaction_list')
    return render(request, 'finance/transaction_form.html', {'form': form})

def transaction_delete(request, id):
    transaction = get_object_or_404(Transaction, id=id)
    if request.method == 'POST':
        transaction.delete()
        return redirect('transaction_list')
    return render(request, 'finance/transaction_confirm_delete.html', {'transaction': transaction})