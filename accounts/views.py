from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.files.storage import default_storage
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import ProfileImageForm, SignupForm
from .models import Profile


def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            # create the profile that holds the photo
            Profile.objects.create(user=user, profile_image=form.cleaned_data.get('profile_image') or '')
            login(request, user)
            messages.success(request, 'Welcome! Your account has been created.')
            return redirect('workshop_list')
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('workshop_list')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'You are logged in.')
            next_url = request.POST.get('next', '')
            # only follow "next" if it points to our own site
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            return redirect('workshop_list')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form, 'next': request.GET.get('next', '')})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, 'You have been logged out.')
    return redirect('home')


@login_required
def profile_view(request):
    """Show the profile photo and let the user replace it."""
    profile, created = Profile.objects.get_or_create(user=request.user)
    old_image = profile.profile_image.name   # remember the old file name

    if request.method == 'POST':
        form = ProfileImageForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            if old_image and old_image != profile.profile_image.name:
                default_storage.delete(old_image)   # remove the replaced photo
            messages.success(request, 'Profile photo updated.')
            return redirect('profile')
    else:
        form = ProfileImageForm(instance=profile)
    return render(request, 'accounts/profile.html', {'form': form, 'profile': profile})
