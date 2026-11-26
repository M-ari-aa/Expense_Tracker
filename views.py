from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.db.models import Sum
from .models import Transaction
from .forms import Transactionform


# REGISTER
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        email = request.POST.get('email', '')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if not username:
            return render(request, 'register1.html',
                          {'msg': 'Please enter a username'})

        if not password or not confirm:
            return render(request, 'register1.html',
                          {'msg': 'Please enter both passwords'})

        if password != confirm:
            return render(request, 'register1.html',
                          {'msg': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'register1.html',
                          {'msg': 'Username already exists'})

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)
        return redirect('dashboard')
    return render(request, 'register1.html')




def userlogin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login1.html',
                          {'msg': 'Invalid username or password'})
    return render(request, 'login1.html')




def userlogout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    return redirect('dashboard')




def dashboard(request):
    if request.user.is_authenticated:
        trans = Transaction.objects.filter(user=request.user)
        income = trans.filter(type='Income').aggregate(
            Sum('amount')
        )['amount__sum'] or 0
        expense = trans.filter(type='Expense').aggregate(
            Sum('amount')
        )['amount__sum'] or 0
        balance = income - expense
        return render(request, 'dashboard.html', {
            'trans': trans,
            'income': income,
            'expense': expense,
            'balance': balance
        })
    else:
        return redirect('login')



def addtransaction(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = Transactionform(request.POST)
            if form.is_valid():
                trans = form.save(commit=False)
                trans.user = request.user
                trans.save()
                return redirect('dashboard')
        else:
            form = Transactionform()
        return render(request, 'dashboard.html', {
            'form': form,
            'trans': Transaction.objects.filter(user=request.user),
            'editing': False
        })
    else:
        return redirect('login')




def edittransaction(request, id):
    if request.user.is_authenticated:
        trans = Transaction.objects.filter(
            id=id,
            user=request.user
        ).first()
        if trans is None:
            return redirect('dashboard')
        if request.method == 'POST':
            form = Transactionform(
                request.POST,
                instance=trans
            )
            if form.is_valid():
                form.save()
                return redirect('dashboard')
        else:
            form = Transactionform(instance=trans)
        alltrans = Transaction.objects.filter(user=request.user)
        return render(request, 'dashboard.html', {
            'form': form,
            'trans': alltrans,
            'editing': True,
            'edit_id': id
        })
    else:
        return redirect('login')




def deletetransaction(request, id):
    if request.user.is_authenticated:
        trans = Transaction.objects.filter(
            id=id,
            user=request.user
        ).first()
        if trans is not None:
            if request.method == 'POST':
                trans.delete()
        return redirect('dashboard')
    else:
        return redirect('login')





def profile(request):
    if request.user.is_authenticated:
        trans = Transaction.objects.filter(user=request.user)
        income = trans.filter(type='Income').aggregate(
            Sum('amount')
        )['amount__sum'] or 0
        expense = trans.filter(type='Expense').aggregate(
            Sum('amount')
        )['amount__sum'] or 0
        balance = income - expense
        return render(request, 'profile1.html', {
            'income': income,
            'expense': expense,
            'balance': balance,
            'count': trans.count()
        })
    else:
        return redirect('login')