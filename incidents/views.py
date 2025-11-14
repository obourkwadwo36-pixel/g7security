from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import IncidentReport
from .forms import IncidentReportForm

def is_guard(user):
    return user.role == 'staff'

def is_admin(user):
    return user.role == 'admin'

@login_required
@user_passes_test(is_guard)
def report_incident(request):
    if request.method == 'POST':
        form = IncidentReportForm(request.POST, request.FILES)
        if form.is_valid():
            incident = form.save(commit=False)
            incident.guard = request.user
            incident.save()
            return redirect('staff_dashboard')
    else:
        form = IncidentReportForm()
    return render(request, 'report_incident.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def view_incidents(request):
    incidents = IncidentReport.objects.all().order_by('-date_reported')
    return render(request, 'view_incidents.html', {'incidents': incidents})
