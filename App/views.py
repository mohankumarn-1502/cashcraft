from django.shortcuts import render, redirect, get_object_or_404
from .models import Transaction
from django.db.models import Sum
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def dashboard(request):
    if request.method == "POST":
        obj = Transaction()
        obj.user = request.user
        obj.type = request.POST["type"]
        obj.amount = request.POST["amount"]
        obj.category = request.POST["category"]
        obj.date = request.POST["date"]
        obj.save()
        return redirect("dashboard")
        
    transactions = Transaction.objects.filter(user=request.user).order_by("-date")
    income_total = transactions.filter(type="income").aggregate(Sum("amount"))["amount__sum"] or 0
    expense_total = transactions.filter(type="expense").aggregate(Sum("amount"))["amount__sum"] or 0
    balance = income_total - expense_total
    
    return render(request, "dashboard.html",context = {"income_total": income_total,"expense_total": expense_total,"balance": balance,"transactions": transactions,})


def delete_transaction(request, id):
    transaction = get_object_or_404(Transaction, id=id, user=request.user)
    transaction.delete()
    return redirect("dashboard")

def edit_transaction(request, id):
    transaction = get_object_or_404(Transaction, id=id, user=request.user)
    if request.method == "POST":
        transaction.type = request.POST["type"]
        transaction.amount = request.POST["amount"]
        transaction.category = request.POST["category"]
        transaction.date = request.POST["date"]
        transaction.save()
        return redirect("dashboard")
    
    return render(request, "edit_transaction.html", {"transaction": transaction})

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
             return render(request, "register.html", {"error": "Passwords do not match"})
        
        if User.objects.filter(username=username).exists():
             return render(request, "register.html", {"error": "Username already taken"})

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect("dashboard")
    
    return render(request, "register.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        if not User.objects.filter(username=username).exists():
            return render(request, "login.html", {"error": "Username does not exist"})
            
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            return render(request, "login.html", {"error": "Incorrect password"})

    return render(request, "login.html")

def logout_view(request):
    logout(request)
    return redirect("login")
