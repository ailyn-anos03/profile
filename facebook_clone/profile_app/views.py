
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from .models import Profile
from .forms import ProfileForm


def profile_view(request):

    User = get_user_model()

    user, created = User.objects.get_or_create(
        username='profile_owner'
    )

    if created:
        user.set_unusable_password()

    # Set the name displayed on the profile
    if not user.first_name or not user.last_name:
        user.first_name = "Ailyn"
        user.last_name = "Anos"
        user.save()

    profile, created = Profile.objects.get_or_create(
        user=user
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('profile')

    else:
        form = ProfileForm(instance=profile)

    return render(request, 'profile/profile.html', {
        'profile': profile,
        'form': form,
    })
