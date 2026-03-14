from django.shortcuts import render, get_object_or_404
from .models import Phone


def telefon(request):
    phones = Phone.objects.all()
    context = {
        "phones": phones
    }
    return render(request, "telefon.html", context)

def telefon_detail(request, pk):
    phone = get_object_or_404(Phone, id=pk)
    context = {
        "phone": phone
    }
    return render(request, "telefon_detail.html", context)