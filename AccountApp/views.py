from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import Specialty


def Home(request, name="Visiteur"):
    return HttpResponse(f"Hello, {name}!")


def DetailsSpecialty(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404("Spécialité inexistante")
    return render(
        request,
        "accounts/details_specialty.html",
        {"specialty": specialty},
    )


class ListSpecialtyView(ListView):
    model = Specialty
    template_name = "accounts/list_specialty.html"
    context_object_name = "specialties"


class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = "accounts/form.html"
    fields = ["name"]
    success_url = reverse_lazy("listSpecialties")
