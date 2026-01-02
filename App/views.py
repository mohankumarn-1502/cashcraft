from django.shortcuts import render, redirect, get_object_or_404
from .models import Transaction
from django.db.models import Sum

def dashboard(request):
    if request.method == "POST":
        obj = Transaction()
        obj.type = request.POST["type"]
        obj.amount = request.POST["amount"]
        obj.category = request.POST["category"]
        obj.date = request.POST["date"]
        obj.save()
        
    income_total = Transaction.objects.filter(type="income").aggregate(Sum("amount"))["amount__sum"] or 0
    expense_total = Transaction.objects.filter(type="expense").aggregate(Sum("amount"))["amount__sum"] or 0
    balance = income_total - expense_total
    transactions = Transaction.objects.order_by("-date")
    return render(request, "dashboard.html",context = {"income_total": income_total,"expense_total": expense_total,"balance": balance,"transactions": transactions,})


def delete_transaction(request, id):
    transaction =get_object_or_404(Transaction, id=id)
    transaction.delete()
    return redirect("dashboard")
