from django.shortcuts import render
from django.http import HttpResponse
from .models import Monitor

# Create your views here.
def home(request):
    return render(request,'home.html')

def monitor_list(request):
    monitors = Monitor.objects.all()

    return render(request, 'monitors.html', {
        'monitors': monitors
    })

def monitor_detail(request, monitor_id):
    monitor = Monitor.objects.get(id=monitor_id)

    return render(request, 'monitor_detail.html', {
        'monitor': monitor
    })