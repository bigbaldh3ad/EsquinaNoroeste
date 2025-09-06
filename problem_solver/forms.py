from django import forms

class MatrixForm(forms.Form):
    origenes = forms.IntegerField(min_value=1, label="Número de orígenes")
    destinos = forms.IntegerField(min_value=1, label="Número de destinos")
