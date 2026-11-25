from django.shortcuts import render
from .models import Utilisateur
from .forms import RegistrationUserForm
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib.auth import login
from .models import Entreprise
# Create your views here.
class RegistrationView(CreateView):
    model=Utilisateur
    form_class=RegistrationUserForm
    template_name='registration/register.html'
    success_url =reverse_lazy('entreprises:create')
    def form_valid(self, form):
        rep= super().form_valid(form)
        login(self.request,self.object)
        return rep

class EntrepriseCreateView(CreateView):
    model = Entreprise
    fields = ['raison_sociale', 'matricule_fiscal', 'type_entreprise', 'adresse']
    template_name = 'entreprises/form.html'
    success_url = reverse_lazy('expeditions:liste')
    def form_valid(self, form):
        form.instance.gerant = self.request.user
        return super().form_valid(form)