from django.shortcuts import render, redirect
from .models import Expense
from django.db.models import Sum
def index(request):
    expenses = Expense.objects.all().order_by('-date')
    total_amount = Expense.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    
    return render(request, "expenses/index.html", {"expenses": expenses, "total_amount": total_amount})
# total_amount = Expense.objects.aggregate(Sum('amount'))['amount__sum'] or 0

def add(request):
    #if user submitted the form
    if request.method == "POST":
        #get data from form
        amount = request.POST.get('amount')
        category = request.POST.get('category')
        description = request.POST.get('description', '')
        #
        if amount and category:
            Expense.objects.create(
                amount=float(amount),
                category=category,
                description=description
            )
            return redirect("/")
    return render(request, "expenses/add.html")

# def total(request):
#     expenses = Expense.objects.all()
#     total_amount = sum(expense.amount for expense in expenses)
#     return render(request, "expenses/index.html", {"total_amount": total_amount})



