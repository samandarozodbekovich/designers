from django.contrib.auth.models import User
from django.urls import reverse_lazy
from django.views.generic import CreateView
from apps.users.forms import RegistrationForm


class RegisterView(CreateView):
    model = User
    form_class = RegistrationForm
    template_name = "registration/register.html"
    success_url = reverse_lazy("login")