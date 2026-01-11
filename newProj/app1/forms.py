from django import forms
from django.forms import ModelForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import (
    BookingModel,
    EquipmentModel,
    PaymentModel,
    IncidentModel
)

#BOOKING FORM , INCLUDES ALL BOOKINGS DETAILS FOR BOOKING FORM
class BookingForm(forms.ModelForm):
    class Meta:
        model = BookingModel
        fields = [
            'first_name',
            'last_name',
            'email',
            'booking_date',
            'booking_time',
            'group_size',
            'child_tickets',
            'adult_tickets',
            'student_tickets',
            'activity',
            'equipment',
            'equipment_use_count',
        ]

        widgets = {
            'booking_date': forms.DateInput(attrs={'type': 'date'}),
            'booking_time': forms.TimeInput(attrs={'type': 'time'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'unknown@email.com'
            }),
        }

    #CALCULATES TICKETS
    def clean(self):
        cleaned_data = super().clean()
        total_tickets = (
            cleaned_data.get('child_tickets', 0) +
            cleaned_data.get('adult_tickets', 0) +
            cleaned_data.get('student_tickets', 0)
        )
        #ENSURES TICKETS ARE ADDED CURRECTLY 
        if total_tickets != cleaned_data.get('group_size'):
            raise forms.ValidationError(
                "Total tickets must match group size."
            )

        return cleaned_data


#EQUIPMENT FORM, INCLUDES ALL THINGS REGARDING EQUIPMENTS FOR ADMIN USE
class EquipmentForm(forms.ModelForm):
    class Meta:
        model = EquipmentModel
        fields = [
            'equipment_type',
            'equipment_condition',
            'equipment_wearfactor',
        ]

#PAYMENT FORM USED TO STORE PAYMENT INFORMATION
class PaymentForm(forms.ModelForm):
    class Meta:
        model = PaymentModel
        fields = []  # AUTOMATICALLY SETS PAYMENT DATE


#INCIDENT FORM, INCLUDES ALL FIELDS NEEDED FOR ADMIN TO MAKE A REPORT
class IncidentForm(forms.ModelForm):
    class Meta:
        model = IncidentModel
        fields = [
            'incident_date',
            'incident_description',
            'incident_severity',
            'action_taken',
        ]

        widgets = {
            'incident_date': forms.DateInput(attrs={'type': 'date'}),
            'incident_description': forms.Textarea(attrs={'rows': 4}),
        }


#REGRISTRATION FORM, INCLUDES ALL FIELDS NEEDED FOR USER REGRISTRATION
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name= forms.TextInput(attrs={'class': 'form-control'}),
    last_name = forms.TextInput(attrs={'class': 'form-control'}),

    class Meta:
        model = User
        fields = ['first_name','last_name','username', 'email', 'password1', 'password2']
