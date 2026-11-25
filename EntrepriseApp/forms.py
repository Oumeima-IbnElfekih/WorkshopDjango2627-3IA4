
from django.contrib.auth.forms import UserCreationForm
from .models import Utilisateur

class RegistrationUserForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Utilisateur
        fields=('username','email','telephone')
