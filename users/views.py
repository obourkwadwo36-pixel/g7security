from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from .forms import UserRegisterForm, UserLoginForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404
from guards.models import GuardProfile
from clients.models import ClientProfile
from django.contrib.auth import get_user_model

User = get_user_model()

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            # ✅ Fixed redirect to namespaced login
            return redirect('accounts:login')
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # Redirect by role
            if user.role == 'admin':
                return redirect('accounts:admin_dashboard')
            elif user.role == 'client':
                return redirect('accounts:client_dashboard')
            else:
                return redirect('accounts:staff_dashboard')
    else:
        form = UserLoginForm()
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    # ✅ Fixed redirect to namespaced login
    return redirect('accounts:login')


def index(request):
    return render(request, "index.html")


# ✅ Admin-only access
def is_admin(user):
    return user.role == 'admin'


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    guards = GuardProfile.objects.all()
    clients = ClientProfile.objects.all()
    return render(request, 'admin_dashboard.html', {'guards': guards, 'clients': clients})


@login_required
def client_dashboard(request):
    return render(request, 'client_dashboard.html')


@login_required
def staff_dashboard(request):
    return render(request, 'staff_dashboard.html')

# users/views.py

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def view_reports(request):
    return render(request, 'client_reports.html')

@login_required
def view_schedule(request):
    return render(request, 'client_schedule.html')

@login_required
def contact_support(request):
    return render(request, 'client_support.html')

