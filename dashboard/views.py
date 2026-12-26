from django.shortcuts import render,get_object_or_404,redirect
from .forms import MonitorForm
from .models import Monitor
from django.db import IntegrityError, transaction
from django.contrib import messages

# Create your views here.
def home(request):
    context = {
        'total_monitors': Monitor.objects.count(),
        'active_monitors': Monitor.objects.filter(is_active=True).count(),
        'inactive_monitors': Monitor.objects.filter(is_active=False).count(),
        'recent_monitors': Monitor.objects.order_by('-created_at')[:5],
    }

    return render(request, 'home.html', context)

def monitor_list(request):
    monitors = Monitor.objects.all()

    return render(request, 'monitors.html', {
        'monitors': monitors
    })

def monitor_detail(request, monitor_id):
    monitor = get_object_or_404(Monitor,id=monitor_id)
    
    return render(request, 'monitor_detail.html', {
        'monitor': monitor
    })

def create_monitor(request):
    if request.method == 'POST':
        form = MonitorForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    form.save()

                messages.success(request, 'Monitor created successfully!')
                return redirect('monitor_list')

            except IntegrityError:
                form.add_error(
                    None,
                    'This monitor already exists.'
                )

    else:
        form = MonitorForm()

    return render(request, 'create_monitor.html', {
        'form': form
    })