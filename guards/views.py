from django.shortcuts import render, redirect, get_object_or_404
from .models import Guard
from .forms import GuardForm

def guard_list(request):
    guards = Guard.objects.all()
    return render(request, 'guard_list.html', {'guards': guards})


def add_guard(request):
    if request.method == 'POST':
        form = GuardForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('guard_list')
    else:
        form = GuardForm()
    return render(request, 'add_guard.html', {'form': form})


def edit_guard(request, guard_id):
    guard = get_object_or_404(Guard, id=guard_id)
    if request.method == 'POST':
        form = GuardForm(request.POST, instance=guard)
        if form.is_valid():
            form.save()
            return redirect('guard_list')
    else:
        form = GuardForm(instance=guard)
    return render(request, 'edit_guard.html', {'form': form})


def delete_guard(request, guard_id):
    guard = get_object_or_404(Guard, id=guard_id)
    if request.method == 'POST':
        guard.delete()
        return redirect('guard_list')
    return render(request, 'confirm_delete.html', {'object': guard, 'type': 'Guard'})

from django.shortcuts import render, redirect
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .models import Attendance

@login_required
def check_in(request):
    guard = request.user
    today = timezone.now().date()

    # Prevent double check-in
    attendance, created = Attendance.objects.get_or_create(guard=guard, date=today)
    if attendance.check_in:
        message = "You have already checked in today."
    else:
        attendance.check_in = timezone.now().time()
        attendance.status = 'Present'
        attendance.save()
        message = "Check-in successful."

    return render(request, 'attendance_success.html', {'message': message})


@login_required
def check_out(request):
    guard = request.user
    today = timezone.now().date()

    try:
        attendance = Attendance.objects.get(guard=guard, date=today)
        if attendance.check_out:
            message = "You have already checked out today."
        else:
            attendance.check_out = timezone.now().time()
            attendance.save()
            message = "Check-out successful."
    except Attendance.DoesNotExist:
        message = "You haven’t checked in today."

    return render(request, 'attendance_success.html', {'message': message})


@login_required
def attendance_list(request):
    # Admin can view all attendance records
    records = Attendance.objects.select_related('guard').order_by('-date')
    return render(request, 'attendance_list.html', {'records': records})

