from django.contrib.auth.views import PasswordChangeView
from django import forms

class MyPasswordChangeView(PasswordChangeView):
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields.values():
            field.widget.attrs['class'] = 'form-control py-3'
        return form