# Create your views here.
import string

from accounts.models import UserProfile
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render


@login_required
def feed(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    return render(request=request, template_name="snipes/feed.html")
