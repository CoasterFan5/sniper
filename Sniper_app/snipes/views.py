# Create your views here.

from accounts.models import UserProfile
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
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
    return render(
        request=request,
        template_name="snipes/create.html",
    )
