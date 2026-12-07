from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth import get_user_model

from .forms import ProfileForm, UserForm
from .models import UserProfile, Friendship


class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("home")
    template_name = "registration/signup.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        # Create a UserProfile instance for the new user
        UserProfile.objects.create(user=self.object)
        login(self.request, self.object)  # Log the user in after signup
        return response


def profileview(request, username):
    # retrieve the UserProfile instance for the given username
    profile = get_object_or_404(UserProfile, user__username=username)
    # pass that shit along to the template
    return render(request, "accounts/profile.html", {"profile": profile})


@login_required
def edit_profile(request):
    profile = get_object_or_404(UserProfile, user=request.user)

    if request.method == "POST":
        user_form = UserForm(request.POST, instance=request.user)
        profile_form = ProfileForm(request.POST, instance=profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect("profile", username=request.user.username)
    else:
        user_form = UserForm(instance=request.user)
        profile_form = ProfileForm(instance=profile)

    return render(
        request,
        "accounts/edit_profile.html",
        {
            "user_form": user_form,
            "profile_form": profile_form,
            "profile": profile,
        },
    )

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