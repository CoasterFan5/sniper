from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Friendship
from accounts.models import UserProfile

# Create your views here.

@login_required
def search_profiles(request):
    query = request.GET.get("q", "").strip()
    results = []
    if query:
        results = (
            UserProfile.objects.filter(user__username__icontains=query)
            .exclude(user=request.user)
            .select_related("user")[:20]
        )
    return render(
        request, "accounts/FriendSearch.html", {"query": query, "results": results}
    )

@login_required
@require_POST
def send_friend_request(request, profile_id):
    me = get_object_or_404(UserProfile, user=request.user)
    target = get_object_or_404(UserProfile, id=profile_id)

    if target == me:
        messages.error(request, "You can't friend yourself.")
    elif Friendship.objects.filter(
        Q(from_user=me, to_user=target) | Q(from_user=target, to_user=me)
    ).exists():
        messages.info(request, "A friendship or request already exists.")
    else:
        Friendship.objects.create(
            from_user=me, to_user=target, status=Friendship.PENDING
        )
        messages.success(
            request, f"Friend request sent to {target.user.username}."
        )

    return redirect(request.META.get("HTTP_REFERER", "search_profiles"))