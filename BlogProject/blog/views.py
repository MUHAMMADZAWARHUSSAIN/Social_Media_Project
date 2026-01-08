from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.views.generic import ListView, CreateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from .forms import UserRegistrationForm, PostForm
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from .models import Post, Like, Comment, Follow

class UserRegistrationView(CreateView):
    model = User
    form_class = UserRegistrationForm
    template_name='blog/register.html'
    success_url = reverse_lazy('login')


class UserLoginView(LoginView):
    template_name='blog/login.html'

    def get_success_url(self):
        return reverse_lazy('list-data')


class ListDataView(LoginRequiredMixin, ListView):
    model = Post
    template_name = 'blog/list_data.html'
    context_object_name = 'posts'


class PostData(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    success_url = reverse_lazy('list-data')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    

class LikeView(LoginRequiredMixin, View):
    def get(self, request, post_id):
        post = get_object_or_404(Post, id = post_id)
        like, created = Like.objects.get_or_create(user=request.user, post=post)
        if not created:
            like.delete()
        return redirect('list-data')
    

class ProfileUser(LoginRequiredMixin, DetailView):
    model = User
    template_name = 'blog/profile.html'
    context_object_name = 'profile'
    slug_field = 'username'
    slug_url_kwarg = 'username'

    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        user_profile = self.get_object()

        context['post'] = Post.objects.filter(auther=user_profile)

        return context
