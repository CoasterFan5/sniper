from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Friendship
from accounts.models import UserProfile

# Create your views here.

@login_required
def friend_list(request):
    me = get_object_or_404(UserProfile, user=request.user)
    friendships = (
        Friendship.objects.filter(status=Friendship.ACCEPTED)
        .filter(Q(from_user=me) | Q(to_user=me))
        .select_related("from_user__user", "to_user__user")
    )
    return render(
        request,
        "friends/list.html",
        {"friendships": friendships, "profile": me},
    )


@login_required
def friend_requests(request):
    me = get_object_or_404(UserProfile, user=request.user)
    received = Friendship.objects.filter(
        to_user=me, status=Friendship.PENDING
    ).select_related("from_user__user")
    sent = Friendship.objects.filter(
        from_user=me, status=Friendship.PENDING
    ).select_related("to_user__user")
    return render(
        request,
        "accounts/friend_requests.html",
        {"received": received, "sent": sent},
    )
        
@login_required
@require_POST
def respond_to_request(request, friendship_id):
    """Accept or decline a request sent to me."""
    me = get_object_or_404(UserProfile, user=request.user)
    friendship = get_object_or_404(
        Friendship, id=friendship_id, to_user=me, status=Friendship.PENDING
    )
    action = request.POST.get("action")

    if action == "accept":
        friendship.status = Friendship.ACCEPTED
        friendship.save(update_fields=["status"])
        messages.success(
            request, f"You are now friends with {friendship.from_user.user.username}."
        )
    elif action == "decline":
        friendship.status = Friendship.DECLINED
        friendship.save(update_fields=["status"])
        messages.info(request, "Friend request declined.")
    else:
        messages.error(request, "Invalid action.")

    return redirect("friends:friend_requests")


@login_required
@require_POST
def cancel_request(request, friendship_id):
    """Withdraw a request I sent."""
    me = get_object_or_404(UserProfile, user=request.user)
    friendship = get_object_or_404(
        Friendship, id=friendship_id, from_user=me, status=Friendship.PENDING
    )
    friendship.delete()
    messages.info(request, "Friend request cancelled.")
    return redirect(request.META.get("HTTP_REFERER", "friends:search"))


@login_required
@require_POST
def remove_friend(request, friendship_id):
    me = get_object_or_404(UserProfile, user=request.user)
    friendship = get_object_or_404(
        Friendship,
        Q(from_user=me) | Q(to_user=me),
        id=friendship_id,
        status=Friendship.ACCEPTED,
    )
    friendship.delete()
    messages.info(request, "Friend removed.")
    return redirect("friends:list")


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
        request, "friends/FriendSearch.html", {"query": query, "results": results}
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
