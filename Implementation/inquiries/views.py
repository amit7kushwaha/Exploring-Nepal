from django.shortcuts import render, redirect
from django.core.mail import mail_admins
from .forms import InquiryForm

def new_inquiry(request):
    if request.method == "POST":
        form = InquiryForm(request.POST)
        if form.is_valid():
            inq = form.save()
            try:
                mail_admins("New travel inquiry", f"{inq.name} <{inq.email}>\n\n{inq.message}", fail_silently=True)
            except Exception:
                pass
            return redirect("inquiry_done")  # PRG prevents duplicate submits
    else:
        form = InquiryForm(initial={"destination": request.GET.get("destination")})
    return render(request, "inquiry_form.html", {"form": form})

def inquiry_done(request):
    return render(request, "inquiry_done.html")
