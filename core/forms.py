from django import forms
from .models import DataFile

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UploadFileForm(forms.ModelForm):
    class Meta:
        model = DataFile
        fields = ['file']

        widgets = {
            'file': forms.FileInput(attrs={
                'class': 'block w-full text-sm text-gray-900 border border-gray-300 rounded-lg cursor-pointer bg-gray-50 focus:outline-none p-2.5',
                'accept': '.csv' 
            })
        }


#--- FORMULAIRE D'INSCRIPTION ---
class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email'] 

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # On ajoute du style Tailwind 
        for field in self.fields.values():
            field.widget.attrs['class'] = 'w-full border-gray-300 rounded-lg shadow-sm focus:ring-primary focus:border-primary p-3 border mt-1'