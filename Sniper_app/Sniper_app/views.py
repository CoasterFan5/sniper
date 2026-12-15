from accounts.models import UserProfile
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from snipes.models import Snipe


@login_required
def home_view(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    snipes_list = Snipe.objects.order_by("-created").filter(
        Q(recipient=profile) | Q(creator=profile)
    )
    return render(
        request=request,
        template_name="home.html",
        context={"snipes_list": snipes_list, "user": profile.user},
    )
