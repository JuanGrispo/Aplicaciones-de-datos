from django import forms
from django.contrib.auth.models import User
from .models import GraphConf

#User config form
class userForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','password']

#User graph config form
class configForm(forms.ModelForm):
    class Meta:
        model=GraphConf
        fields=['user','name','description']


class optionsForm(forms.ModelForm):

    #Checkbox options
    calc_max_min = forms.BooleanField(required=False, label="Calcular Máximos y Mínimos")
    calc_roots = forms.BooleanField(required=False, label="Calcular Raíces")
    calc_diff = forms.BooleanField(required=False, label="Derivar")
    calc_int = forms.BooleanField(required=False, label="Integrar")
    calc_fft = forms.BooleanField(required=False, label="Aplicar FFT")
    calc_interp = forms.BooleanField(required=False, label="Interpolación Lagrange")

    class Meta:
        model = GraphConf
        fields = [
            'formula', 'xinf', 'xsup', 'yinf', 'ysup', # Función
            'xlim',                                    # Límites
            'x_numeric_root',                          # Raíz numérica
            'xinf_integrate', 'xsup_integrate'         # Integración numérica
        ]


