from django import forms
from website.models import Publication


class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = "__all__"
