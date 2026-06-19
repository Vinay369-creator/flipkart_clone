from django import forms

from .models import *
class useraddmodelform(forms.ModelForm):

    class Meta:
        model = DeliveryAddress

        # fields = ['name', 'mobile', 'pincode', 'locality', 'address', 'city', 'state', 'address_type', 'alternative_mobile','landmark' ]
        exclude = ['user_list']
        widgets = { 'name': forms.TextInput(attrs={'placeholder': 'Name' }),'mobile': forms.TextInput(attrs={'placeholder': '10-digit mobile number'}),
        'pincode': forms.TextInput(attrs={'placeholder': 'Pincode' }),'locality': forms.TextInput(attrs={'placeholder': 'Locality' }),
        'address': forms.Textarea(attrs={'placeholder': 'Address (Area and Street)', 'rows': 4}),'city': forms.TextInput(attrs={ 'placeholder': 'City/District/Town' }),'state':forms.Select(),
        'landmark': forms.TextInput(attrs={'placeholder': 'Landmark (Optional)' }),'alternative_mobile': forms.TextInput(attrs={'placeholder': 'Alternate Phone (Optional)' }),'address_type':forms.Select()
        }
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            print(self.fields['address_type'].choices)