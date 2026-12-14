from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.db import transaction

from .forms import ProfileForm, UserForm
from .models import UserProfile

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

        #TODO: steal dylans code for image handling for pfps here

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

@transaction.atomic
def accept(self):
    self.status = self.ACCEPTED
    self.save()
    self.from_user.friends_list.add_friend(self.to_user)
    self.to_user.friends_list.add_friend(self.from_user)

def decline(self):
    self.status = self.DECLINED
    self.save()
