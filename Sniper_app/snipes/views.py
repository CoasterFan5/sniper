import requests
from accounts.models import UserProfile
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Snipe


@login_required
def createSnipe(request):
    if request.method == "POST":
        profile = get_object_or_404(UserProfile, user=request.user)
        # Upload the image
        payload = {"username": "alex", "description": "Profile picture"}
        files = {"file": ("image.jpg", request.FILES["image"], "image/jpeg")}
        response = requests.post(
            "https://m.coasterfan5.com",
            data=payload,
            files=files,
            headers={"Authorization": settings.MEDIA_API_KEY},
        )
        fileKey = response.json()["saved"]

        # we will now create a snipe with no recipient for tagging later
        s = Snipe(creator=profile, image_url=fileKey)
        s.save()
        return redirect(f"/snipes/take/{s.pk}")
        # get the uploaded file
    return render(
        request=request,
        template_name="snipes/create.html",
    )


@login_required
def finishSnipe(request, id):
    profile = get_object_or_404(UserProfile, user=request.user)
    snipe = get_object_or_404(Snipe, pk=id)
    if profile.pk != snipe.creator.pk:
        return redirect("/snipes/take")
    if request.method == "POST":
        targetId = request.POST.get("userId")
        target = get_object_or_404(UserProfile, pk=targetId)
        snipe.recipient = target
        snipe.save()
        return redirect("/")
    if snipe.recipient:
        return redirect("/snipes/take")
    return render(
        request=request,
        template_name="snipes/finish.html",
    )


@login_required
def search_users(request):
    query = request.GET.get("u", "").strip()
    if query:
        items = UserProfile.objects.filter(user__username__icontains=query)[:20]
    else:
        items = UserProfile.objects.all()[:20]

    return render(request, "snipes/partials/users.html", {"items": items})
