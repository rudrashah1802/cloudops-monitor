from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError, transaction
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

from .forms import MonitorForm
from .models import Monitor


@login_required(login_url='/login/')
def home(request):
    user_monitors = Monitor.objects.filter(user=request.user)

    context = {
        'total_monitors': user_monitors.count(),
        'active_monitors': user_monitors.filter(is_active=True).count(),
        'inactive_monitors': user_monitors.filter(is_active=False).count(),
        'recent_monitors': user_monitors.order_by('-created_at')[:5],
    }

    return render(request, 'home.html', context)


@login_required(login_url='/login/')
def monitor_list(request):
    monitors = Monitor.objects.filter(user=request.user)

    return render(request, 'monitors.html', {
        'monitors': monitors
    })


@login_required(login_url='/login/')
def monitor_detail(request, monitor_id):
    monitor = get_object_or_404(
        Monitor,
        id=monitor_id,
        user=request.user
    )

    return render(request, 'monitor_detail.html', {
        'monitor': monitor
    })


@login_required(login_url='/login/')
def create_monitor(request):
    if request.method == 'POST':
        form = MonitorForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    monitor = form.save(commit=False)
                    monitor.user = request.user
                    monitor.save()

                messages.success(request, 'Monitor created successfully!')
                return redirect('monitor_list')

            except IntegrityError:
                form.add_error(None, 'This monitor already exists.')

    else:
        form = MonitorForm()

    return render(request, 'create_monitor.html', {
        'form': form
    })
@login_required(login_url='/accounts/login/')
def edit_monitor(request, monitor_id):

    monitor = get_object_or_404(
        Monitor,
        id=monitor_id,
        user=request.user
    )

    if request.method == 'POST':
        form = MonitorForm(request.POST, instance=monitor)

        if form.is_valid():
            try:
                with transaction.atomic():
                    form.save()

                messages.success(request, 'Monitor updated successfully!')
                return redirect('monitor_detail', monitor_id=monitor.id)

            except IntegrityError:
                form.add_error(None, 'This monitor already exists.')

    else:
        form = MonitorForm(instance=monitor)

    return render(request, 'edit_monitor.html', {
        'form': form,
        'monitor': monitor
    })
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                'Your account has been created successfully!'
            )

            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })

@login_required(login_url='/accounts/login/')
def delete_monitor(request, monitor_id):

    monitor = get_object_or_404(
        Monitor,
        id=monitor_id,
        user=request.user
    )

    if request.method == 'POST':
        monitor_name = monitor.name
        monitor.delete()

        messages.success(
            request,
            f'{monitor_name} deleted successfully!'
        )

        return redirect('monitor_list')

    return render(request, 'delete_monitor.html', {
        'monitor': monitor
    })