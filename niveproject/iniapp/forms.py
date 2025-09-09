from django.forms import ModelForm
from . import models
class myform(ModelForm):
    class Meta:
        model=models.information
        fields='__all__'