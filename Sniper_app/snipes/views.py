# Create your views here.


import requests
from accounts.models import UserProfile
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from .models import Snipe


@login_required
def feed(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    snipes_list = Snipe.objects.order_by("-created").filter(recipient=profile)
    return render(
        request=request,
        template_name="snipes/feed.html",
        context={"snipes_list": snipes_list},
    )


@login_required
def createSnipe(request):
    if request.method == "POST":
        # Upload the image
        payload = {"username": "alex", "description": "Profile picture"}
        files = {"file": ("image.jpg", request.FILES["image"], "image/jpeg")}
        response = requests.post(
            "https://m.coasterfan5.com",
            data=payload,
            files=files,
            headers={"Authorization": settings.MEDIA_API_KEY},
        )
        # get the uploaded file
    return render(
        request=request,
        template_name="snipes/create.html",
    )


@login_required
def search_users(request):
    query = request.GET.get("u", "").strip()
    if query:
        items = UserProfile.objects.filter(user__username__icontains=query)
    else:
        items = UserProfile.objects.all()  # Or Item.objects.none()

    return render(request, "snipes/partials/users.html", {"items": items})
