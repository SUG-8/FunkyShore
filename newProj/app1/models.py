from django.db import models
from datetime import timedelta
from django.contrib.auth.models import User
from decimal import Decimal

#EQUIPMENT MODEL INCLUDES ALL INFORMATION REGARDING EQUIPMENT
class EquipmentModel(models.Model):

    EQUIPMENT = [
        ('None','None'),
        ('Helmets', 'Helmets'),
        ('Harness', 'Harness'),
        ('Wetsuits', 'Wetsuits'),
        ('Life vests', 'Life vests'),
        ('Protective footwear', 'Protective footwear')
    ]

    CONDITION = [
        ('N/A','N/A'),
        ('Excellent', 'Excellent'),
        ('Good', 'Good'),
        ('Poor', 'Poor')
    ]

    WEARFACTOR = [
        ('N/A','N/A'),
        ('High Wear', 'High Wear'),
        ('Moderate Wear', 'Moderate Wear'),
        ('Low Wear', 'Low Wear')
    ]

    #ASSES A VALUE TO THE WEAR FACTOR WHICH WILL BE USED LATER TO CALCULATE THE PRICE
    WEARFACTOR_VALUES = [
        (0,'N/A'),
        (2, 'High Wear (2)'),
        (3, 'Moderate Wear (3)'),
        (5, 'Low Wear (5)'), 
          
    ]

    equipment_id = models.AutoField(primary_key=True) #AUTOMATICALLY SETS A NUMBER VALUE TO EACH ENTRY
    equipment_type = models.CharField(max_length=50, choices=EQUIPMENT, default='Helmet')
    equipment_condition = models.CharField(max_length=50, choices=CONDITION, default='Good')
    equipment_wearfactor = models.CharField(max_length=50, choices=WEARFACTOR, default='Moderate Wear')
    wear_factor_value = models.IntegerField(choices=WEARFACTOR_VALUES, default=3)

    def __str__(self):
        return f"{self.equipment_type} ({self.equipment_condition})" #DISPLAYS THE EQUIPMENT E.G. HELMET (GOOD) FORMAT IN THE BOOKING FORM AND IN ADMIN

#PAYMENT MODEL WHICH CALCULATES THE DATE OF PAYMENT
class PaymentModel(models.Model):
    payment_id = models.AutoField(primary_key=True)#AUTOMATICALLY SETS A NUMBER VALUE TO EACH ENTRY
    payment_date = models.DateField(auto_now_add=True) 

#INCIDENT MODEL, TO ALLOW ADMIN TO MAKE REPORTS
class IncidentModel(models.Model):

    SEVERITY = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low')
    ]

    ACTION = [
        ('Action taken', 'Action taken'),
        ('Action in progress', 'Action in progress'),
        ('None', 'None')
    ]

    incident_id = models.AutoField(primary_key=True)#AUTOMATICALLY SETS A NUMBER VALUE TO EACH ENTRY
    incident_date = models.DateField()
    incident_description = models.TextField()
    incident_severity = models.CharField(max_length=50, choices=SEVERITY, default='Low')
    action_taken = models.CharField(max_length=50, choices=ACTION, default='None')

#BOOKING MODELS CONTAINING ALL INFORMATION ON THE BOOKING AND USER  CONNECTE DTO IT
class BookingModel(models.Model):

    booking_id = models.AutoField(primary_key=True)#AUTOMATICALLY SETS A NUMBER VALUE TO EACH ENTRY

    #USER DETAILS
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.EmailField()

    #BOOKING DETAILS
    booking_date = models.DateField()
    booking_time = models.TimeField()
    group_size = models.PositiveIntegerField()
    child_tickets = models.PositiveIntegerField(default=0)
    adult_tickets = models.PositiveIntegerField(default=0)
    student_tickets = models.PositiveIntegerField(default=0)

    date_of_booking = models.DateField(auto_now_add=True)

    #PAYMENT 
    base_rate = models.DecimalField(max_digits=6, decimal_places=2, default=15.00)

    
    #ACTIVITY CHOICES
    ACTIVITY_CHOICES = [
        ('coastal ziplining', 'coastal ziplining'),
        ('Cliff-face climbing routes ', 'Cliff-face climbing routes '),
        ('guided shoreline trails', 'guided shoreline trails'),
        ('sea-kayaking ', 'sea-kayaking '),
        ('paddleboard hire', 'paddleboard hire'),
        ('dedicated children’s session', 'dedicated children’s session')
    ]
    activity = models.CharField(
        max_length=50,
        choices=ACTIVITY_CHOICES,
        default='coastal ziplining'
    )

    #EQUIPMENT DETAILS
    equipment = models.ForeignKey(EquipmentModel, on_delete=models.SET_NULL, null=True, default='None') 
    equipment_use_count = models.IntegerField(default=0)

    #PRICE IS CALCULATED AND DISPLAYED TO THE USER IN THE BOOKING FORM USING THIS CALCULATIONS
    @property 
    def total_cost(self): 
        base_rate = Decimal('15') 
        if self.equipment: 
            return base_rate + (Decimal(self.equipment.wear_factor_value) * self.equipment_use_count) 
        return base_rate