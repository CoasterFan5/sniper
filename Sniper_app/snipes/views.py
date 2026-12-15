import requests
from accounts.models import UserProfile
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from friends.models import Friendship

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
    friends = get_friends(profile)
    return render(request, "snipes/finish.html", {"items": friends})


def get_friends(user: UserProfile):
    qs1 = Friendship.objects.filter(from_user=user)
    qs2 = Friendship.objects.filter(to_user=user)
    friendUsers = []

    for item in qs1:
        friendUsers.append(item.to_user)
    for item in qs2:
        friendUsers.append(item.from_user)

    return friendUsers


@login_required
def get_users(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    query = request.GET.get("u", "").strip()
    friends = get_friends(profile)

    new_friends_list = []
    for item in friends:
        if query.lower() in item.user.username.lower():
            new_friends_list.append(item)

    return render(request, "snipes/partials/users.html", {"items": new_friends_list})
