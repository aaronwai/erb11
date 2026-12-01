from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Contact


# Create your views here.
def contact(request):
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]
        chef_email = request.POST["chef_email"]
        chef_name = request.POST["chef_name"]
        message = request.POST["message"]
        address = request.POST["address"]
        listing_id = request.POST["listing_id"]
        listing = request.POST["listing"]
        phone = request.POST["phone"]
        user_id = request.POST["user_id"]
        if request.user.is_authenticated:
            user_id = request.user.id
            has_contacted = Contact.objects.all().filter(
                listing_id=listing_id, user_id=user_id
            )
            if has_contacted:
                messages.error(request, "You have booked this restaurant")
                return redirect("listings:listing", listing_id=listing_id)
        contact = Contact(
            listing=listing,
            listing_id=listing_id,
            name=name,
            email=email,
            message=message,
            phone=phone,
            user_id=user_id,
            address=address,
        )
        contact.save()
        send_mail(
            "Reservation Request",
            f"""Hello, {chef_name},
             customer : '{name}' is making a reservation request for your {listing}.
              Here is customer request : {message}.
              You may contact customer by phone : {phone}, email : {email}""",
            "aaron.lung.wai@gamil.com",
            [chef_email],
            fail_silently=False,
        )
        messages.success(
            request, "Your request has been sent, restaurant will get back to you soon."
        )
        return redirect("listings:listing", listing_id=listing_id)
    return render(request, "listings:index")


def edit_contact(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)
    if request.method == "POST":
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect("accounts:dashboard")
    else:
        form = ContactForm(instance=contact)
    context = {"form": form, "contact": contact}
    return render(request, "contacts/edit_contact.html", context)


def delete_contact(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)
    contact.delete()
    return redirect("accounts:dashboard")
