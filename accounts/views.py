
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.models import User

from .models import Profile
from .forms import RegisterForm, ProfileForm


def register(request):
    if request.user.is_authenticated:
        return redirect('blog:post_list')
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                'Your account has been created successfully!'
            )
            return redirect('blog:post_list')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })


def user_login(request):
    if request.user.is_authenticated:
        return redirect('blog:post_list')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(request, 'You are now logged in!')
            return redirect('blog:post_list')

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {
        'form': form
    })


@login_required
def user_logout(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have been logged out.')

    return redirect('blog:post_list')


def profile_detail(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=profile_user)

    posts = profile_user.posts.all().order_by('-created_at')

    return render(request, 'accounts/profile_detail.html', {
        'profile_user': profile_user,
        'profile': profile,
        'posts': posts
    })
    

@login_required
def profile_edit(request):
    profile = request.user.profile

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your profile has been updated successfully!'
            )

            return redirect(
                'accounts:profile_detail',
                username=request.user.username
            )

    else:
        form = ProfileForm(instance=profile)

    return render(request, 'accounts/profile_form.html', {
        'form': form
    })


@login_required
def follow_user(request, username):
    if request.method != 'POST':
        return redirect(
            'accounts:profile_detail',
            username=username
        )

    target_user = get_object_or_404(User, username=username)
    target_profile = target_user.profile
    current_profile = request.user.profile

    if current_profile == target_profile:
        messages.error(
            request,
            'You cannot follow yourself.'
        )

    elif current_profile.following.filter(
        id=target_profile.id
    ).exists():
        current_profile.following.remove(target_profile)

        messages.success(
            request,
            f'You unfollowed {username}.'
        )

    else:
        current_profile.following.add(target_profile)

        messages.success(
            request,
            f'You are now following {username}.'
        )

    return redirect(
        'accounts:profile_detail',
        username=username
    )


def user_search(request):
    query = request.GET.get('q', '').strip()

    users = User.objects.none()

    if query:
        users = User.objects.filter(
            username__icontains=query
        ).order_by('username')

    return render(request, 'accounts/user_search.html', {
        'query': query,
        'users': users
    })
