from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import EnergyData
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    data = EnergyData.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {'data': data})

@login_required
def add_data(request):
    if request.method == 'POST':
        EnergyData.objects.create(
            user=request.user,
            date=request.POST['date'],
            units_consumed=request.POST['units']
        )
        return redirect('/')

    return render(request, 'add_data.html')

# Create your views here.
