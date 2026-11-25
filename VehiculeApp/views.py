from django.shortcuts import render
from django.views.generic   import CreateView,ListView,UpdateView,DeleteView
from .models import Vehicule
from django.urls import reverse_lazy
from .forms import VehiculeForm
from django.contrib.auth.mixins import LoginRequiredMixin
# Create your views here.
class VehiculeCreateView(LoginRequiredMixin,CreateView):
    model= Vehicule
    template_name ='vehicules/form.html'
    #fields ='__all__'
    form_class = VehiculeForm
    success_url = reverse_lazy('vehicules:liste')
class VehiculeUpdateView(LoginRequiredMixin,UpdateView):
    model= Vehicule
    template_name ='vehicules/form.html'
    #fields ='__all__'
    form_class = VehiculeForm
    success_url = reverse_lazy('vehicules:liste')
class ListVehiculeView(LoginRequiredMixin,ListView):
    model= Vehicule
    template_name="vehicules/liste.html"
    context_object_name ='vehicules'
class DeleteVehiculeView(LoginRequiredMixin,DeleteView):
    model=Vehicule
    template_name ="vehicules/confirm_delete.html"
    context_object_name ='vehicule'
    success_url = reverse_lazy('vehicules:liste')
