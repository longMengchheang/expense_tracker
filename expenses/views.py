import requests
from datetime import datetime
from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings

FASTAPI_URL = getattr(settings, 'FASTAPI_BASE_URL', 'http://localhost:8000')


def expense_list(request):
    """View all expenses by calling FastAPI backend."""
    try:
        response = requests.get(f"{FASTAPI_URL}/expenses", timeout=10)
        if response.status_code == 200:
            expenses = response.json()
        else:
            expenses = []
            messages.error(request, f"Error fetching expenses: {response.status_code}")
    except requests.exceptions.RequestException as e:
        expenses = []
        messages.error(request, f"Cannot connect to backend: {str(e)}")
    
    # Calculate total
    total = sum(float(expense.get('amount', 0)) for expense in expenses)
    
    # Calculate monthly total (current month)
    current_month = datetime.now().month
    current_year = datetime.now().year
    monthly_total = 0
    
    for expense in expenses:
        created_at = expense.get('created_at')
        if created_at:
            try:
                # Handle ISO format date
                expense_date = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                if expense_date.month == current_month and expense_date.year == current_year:
                    monthly_total += float(expense.get('amount', 0))
            except (ValueError, TypeError):
                pass
    
    # Calculate unique categories count
    categories = set(expense.get('category', '') for expense in expenses if expense.get('category'))
    category_count = len(categories)
    
    return render(request, 'expenses/expense_list.html', {
        'expenses': expenses,
        'total': total,
        'monthly_total': monthly_total,
        'category_count': category_count
    })


def add_expense(request):
    """Add a new expense via FastAPI backend."""
    if request.method == 'POST':
        category = request.POST.get('category', '').strip()
        amount = request.POST.get('amount', '').strip()
        
        if not category or not amount:
            messages.error(request, "Please fill in all fields.")
            return render(request, 'expenses/add_expense.html')
        
        try:
            amount = float(amount)
            if amount <= 0:
                messages.error(request, "Amount must be greater than zero.")
                return render(request, 'expenses/add_expense.html')
        except ValueError:
            messages.error(request, "Invalid amount.")
            return render(request, 'expenses/add_expense.html')
        
        try:
            response = requests.post(
                f"{FASTAPI_URL}/expenses",
                params={'category': category, 'amount': amount},
                timeout=10
            )
            
            if response.status_code == 200:
                messages.success(request, "Expense added successfully!")
                return redirect('expense_list')
            else:
                messages.error(request, f"Error adding expense: {response.status_code}")
        except requests.exceptions.RequestException as e:
            messages.error(request, f"Cannot connect to backend: {str(e)}")
    
    return render(request, 'expenses/add_expense.html')


def expense_detail(request, expense_id):
    """View a single expense by ID."""
    try:
        response = requests.get(f"{FASTAPI_URL}/expenses/{expense_id}", timeout=10)
        if response.status_code == 200:
            expense = response.json()
        elif response.status_code == 404:
            messages.error(request, "Expense not found.")
            return redirect('expense_list')
        else:
            messages.error(request, f"Error fetching expense: {response.status_code}")
            return redirect('expense_list')
    except requests.exceptions.RequestException as e:
        messages.error(request, f"Cannot connect to backend: {str(e)}")
        return redirect('expense_list')
    
    return render(request, 'expenses/expense_detail.html', {'expense': expense})


def delete_expense(request, expense_id):
    """Delete an expense via FastAPI backend."""
    if request.method == 'POST':
        try:
            response = requests.delete(f"{FASTAPI_URL}/expenses/{expense_id}", timeout=10)
            if response.status_code == 200:
                messages.success(request, "Expense deleted successfully!")
            elif response.status_code == 404:
                messages.error(request, "Expense not found.")
            else:
                messages.error(request, f"Error deleting expense: {response.status_code}")
        except requests.exceptions.RequestException as e:
            messages.error(request, f"Cannot connect to backend: {str(e)}")
        return redirect('expense_list')
    
    # GET request - show confirmation page
    try:
        response = requests.get(f"{FASTAPI_URL}/expenses/{expense_id}", timeout=10)
        if response.status_code == 200:
            expense = response.json()
        elif response.status_code == 404:
            messages.error(request, "Expense not found.")
            return redirect('expense_list')
        else:
            messages.error(request, f"Error fetching expense: {response.status_code}")
            return redirect('expense_list')
    except requests.exceptions.RequestException as e:
        messages.error(request, f"Cannot connect to backend: {str(e)}")
        return redirect('expense_list')
    
    return render(request, 'expenses/delete_expense.html', {'expense': expense})
