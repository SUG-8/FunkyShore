from django.shortcuts import render, redirect, get_object_or_404
from .forms import (
    BookingForm,
    EquipmentForm,
    PaymentForm,
    IncidentForm,
    RegisterForm
)
from .models import BookingModel
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import datetime, timedelta 
from django.utils.timezone import make_aware


#NOT LOGGED USERS

#HOMEPAGE VIEW
def homepage(request):
    return render(request, 'homepage.html')


#MAKING A BOOKIG WHILST LOGGED OUT
def create_booking(request):

    success = False
    new_data = ""
    booking = None

    if request.method == 'GET':
        form = BookingForm()

    else:
        form = BookingForm(request.POST)

        if form.is_valid():

            #SAVE BOOKING
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()

            success = True
            messages.success(request, 'Booking was successfully.')
            new_data = form.cleaned_data

    return render(request, 'create_booking.html', {
        'form': form,
        'success': success,
        'new_data': new_data,
        'booking':booking
    })


#FAQ VIEW
def faq(request):
    return render(request, 'faq.html')

#LOG IN VIEW
def log_in(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('member')
        else:
            messages.error(request, "There was an error logging in")
            return redirect('log_in')
    else:
        return render(request, 'log_in.html', {})

#SIGN UP VIEW
def sign_up(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.first_name = form.cleaned_data.get('first_name')
            user.last_name = form.cleaned_data.get('last_name')
            user.email = form.cleaned_data.get('email')
            user.username = user.username.lower()
            user.save()
            messages.success(request, 'You have signed up successfully.')
            login(request, user)
            return redirect('log_in')
    else:
        form = RegisterForm()
    return render(request, 'sign_up.html', {'form': form})



#LOGGED USERS

# BOOKING WHILE LOGGED IN
def book_logged(request):

    success = False
    new_data = ""
    booking = None

    if request.method == 'GET':
        form = BookingForm()

    else:
        form = BookingForm(request.POST)

        if form.is_valid():

            #SAVE FORM
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()

            success = True
            messages.success(request, 'Booking was successfully.')
            new_data = form.cleaned_data

    return render(request, 'book_logged.html', {
        'form': form,
        'success': success,
        'new_data': new_data,
        'booking':booking
    })


# MEMBER DASHBOARD VIEW
@login_required
def member(request):
    #FILTERS BY USER
    upcoming = BookingModel.objects.filter(
        user=request.user,
        booking_date__gte=timezone.now().date()
    ).order_by('booking_date')

    return render(request, 'member.html', {
        'upcoming': upcoming ,
        
    })



# UPCOMING BOOKINGS VIEW
@login_required
def upcoming_bookings(request):
    #FILTERS BY USER
    bookings = BookingModel.objects.filter(
        user=request.user,
        booking_date__gte=timezone.now().date()
    ).order_by('booking_date')

    return render(request, 'upcoming_bookings.html', {
        'bookings': bookings
    })



# PAST BOOKINGS VIEW
@login_required
def past_bookings(request):
    #FILTERS BY USER
    bookings = BookingModel.objects.filter(
        user=request.user,
        booking_date__lt=timezone.now().date()
    ).order_by('-booking_date')

    return render(request, 'past_bookings.html', {
        'bookings': bookings
    })



# EDIT A BOOKING VIEW
@login_required
def edit_booking(request, booking_id):
    #FILTERS BY USER
    booking = get_object_or_404(BookingModel, booking_id=booking_id, user=request.user)

    now = make_aware(datetime.now())
    booking_datetime = make_aware(datetime.combine(booking.booking_date, booking.booking_time))

    # PREVENTS USERS FROM EDITING A BOOKING IS IT'S 48 HOURS UNTIL THE ACTIVITY STARTS
    if booking_datetime - now <= timedelta(hours=48):
        messages.error(request, "You cannot edit a booking within 48 hours of the activity.")
        return redirect('viewAll')

    if request.method == "POST":
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save() 
            messages.success(request, "Booking updated successfully!") 
            return redirect('viewAll')
            
    else:
        form = BookingForm(instance=booking)

    return render(request, 'edit_booking.html', {'form': form, 'booking': booking})



#VIEW ALL (BOOKINGS) VIEW
@login_required
def viewAll(request):
    #FILTERS BY USER
    bookings = BookingModel.objects.filter(user=request.user)

    now = make_aware(datetime.now())


    #SCANS THE BOOKING TO SEE WHICH ONES CAN AND CANNOT BE EDITED BY THE USER
    for b in bookings:
        booking_datetime = make_aware(datetime.combine(b.booking_date, b.booking_time))
        b.can_edit = booking_datetime - now > timedelta(hours=48)

    return render(request, 'viewAll.html', {'bookings': bookings})


#DELETE (BOOKING) VIEW
def delete(request, booking_id):
    booking = get_object_or_404(BookingModel, pk=booking_id, user=request.user)
    booking.delete()
    messages.success(request, "Booking Deleted successfully!") 
    return redirect('viewAll')


