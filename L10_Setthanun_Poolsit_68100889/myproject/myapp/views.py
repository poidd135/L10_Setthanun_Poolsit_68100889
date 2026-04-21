from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from myapp.models import Person

def index(request):
    all_Person = Person.objects.all()
    return render(request, "index.html", {"all_person": all_Person})

def about(request):
    return render(request, "about.html")

def form(request):
    return render(request, "form.html")

def edit_person(request, id):
    person = get_object_or_404(Person, id=id)
    if request.method == "POST":
        person.name = request.POST.get("name")
        person.age = request.POST.get("age")
        person.save()
        return redirect("index")
    return render(request, "edit.html", {"person": person})

def delete_person(request, id):
    person = get_object_or_404(Person, id=id)
    if request.method == "POST":
        person.delete()
        return redirect("index")
    return render(request, "delete.html", {"person": person})