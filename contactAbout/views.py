from django.shortcuts import render
from django.http import JsonResponse
from django.db import transaction

from contactAbout.models import Message
from others.models import TrustUs
from website.regex import check_phone_number_not_required, checkIfEmailRequired, checkIfStringRequired

# Create your views here.

def aboutUs(request):
    trusts = TrustUs.objects.filter(state=True)
    context = {
        'trusts':trusts
    }
    return render(request, 'about.html', context)


@transaction.atomic
def ContactUs(request):
    if request.method == 'POST':
        errors = {}
        data = request.POST
        name = checkIfStringRequired('name', data['name'], errors)
        email = checkIfEmailRequired('email', data['email'], errors)
        phone = check_phone_number_not_required('phone', data['phone'], errors)
        message = checkIfStringRequired('message', data['message'], errors)
        if not errors:
            Message.objects.create(name=name, email=email, phone=phone, message=message)
            return JsonResponse({'success':True}, status=200)
        else:
            return JsonResponse(errors, status=400)
    return render(request, 'contact.html')
    
