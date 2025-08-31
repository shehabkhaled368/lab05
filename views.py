from django.shortcuts import render, redirect
from .models import Contact
from .forms import ContactForm, ContactModelForm

def form_view1(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        if not name or not email:
            return render(request, "form1.html", {"error": "Name and Email are required!"})
        Contact.objects.create(name=name, email=email, message=message)
        return redirect("success")
    return render(request, "form1.html")

def form_view2(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            return redirect("success")
    else:
        form = ContactForm()
    return render(request, "form2.html", {"form": form})

def form_view3(request):
    if request.method == "POST":
        form = ContactModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("success")
    else:
        form = ContactModelForm()
    return render(request, "form3.html", {"form": form})

def success(request):
    return render(request, "success.html")
