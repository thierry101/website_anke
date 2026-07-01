from django.shortcuts import render

from home.models import AllServices, SettingForm
from others.models import TrustUs

# Create your views here.



def indexHome(request):
    setting = SettingForm.objects.filter().first()
    services = AllServices.objects.all()[:6]
    trusts = TrustUs.objects.filter(state=True)
    context = {
        "setting": setting,
        "services": services,
        'trusts':trusts
    }
    
    return render(request, 'index.html', context)


def functionalities(request):
    # setting = SettingForm.objects.filter().first()
    services = AllServices.objects.all()
    context = {
        "services": services,
    }
    
    return render(request, 'functionalities.html', context)