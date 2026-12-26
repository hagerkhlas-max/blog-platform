from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Post, Comment
from .forms import PostForm, CommentForm



def post_list(request):
    posts = Post.objects.all().order_by('-created_at')

    paginator = Paginator(posts, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'blog/post_list.html', {
        'posts': page_obj,
        'page_obj': page_obj
    })

    


@login_required
def feed(request):
    following_profiles = request.user.profile.following.all()

    following_users = following_profiles.values_list(
        'user_id',
        flat=True
    )

    posts = Post.objects.filter(
        author__id__in=following_users
    ).order_by('-created_at')

    paginator = Paginator(posts, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'blog/feed.html', {
        'posts': page_obj,
        'page_obj': page_obj
    })




def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    return render(request, 'blog/post_detail.html', {
        'post': post
    })


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()

            messages.success(request, 'Your post has been published!')
            return redirect('blog:post_list')
    else:
        form = PostForm()

    return render(request, 'blog/post_form.html', {
        'form': form
    })


@login_required
def post_update(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        messages.error(request, 'You are not allowed to edit this post.')
        return redirect('blog:post_detail', post_id=post.id)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)

        if form.is_valid():
            form.save()
            messages.success(request, 'Your post has been updated!')
            return redirect('blog:post_detail', post_id=post.id)
    else:
        form = PostForm(instance=post)

    return render(request, 'blog/post_form.html', {
        'form': form,
        'post': post
    })


@login_required
def post_delete(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        messages.error(request, 'You are not allowed to delete this post.')
        return redirect('blog:post_detail', post_id=post.id)

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Your post has been deleted!')
        return redirect('blog:post_list')

    return render(request, 'blog/post_confirm_delete.html', {
        'post': post
    })


@login_required
def post_like(request, post_id):
    if request.method != 'POST':
        return redirect('blog:post_detail', post_id=post_id)

    post = get_object_or_404(Post, id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect('blog:post_detail', post_id=post.id)


@login_required
def post_comment(request, post_id):
    if request.method != 'POST':
        return redirect('blog:post_detail', post_id=post_id)

    post = get_object_or_404(Post, id=post_id)
    form = CommentForm(request.POST)

    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()

        messages.success(request, 'Your comment has been added!')

    return redirect('blog:post_detail', post_id=post.id)

@login_required
def comment_delete(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    if comment.author != request.user:
        messages.error(request, 'You are not allowed to delete this comment.')
        return redirect('blog:post_detail', post_id=comment.post.id)

    if request.method == 'POST':
        post_id = comment.post.id
        comment.delete()

        messages.success(request, 'Your comment has been deleted!')
        return redirect('blog:post_detail', post_id=post_id)

    return redirect('blog:post_detail', post_id=comment.post.id)



def post_search(request):
    query = request.GET.get('q', '').strip()

    posts = Post.objects.none()

    if query:
        posts = Post.objects.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        ).order_by('-created_at')

    paginator = Paginator(posts, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'blog/post_search.html', {
        'query': query,
        'posts': page_obj,
        'page_obj': page_obj
    })
