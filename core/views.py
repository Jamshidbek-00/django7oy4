from django.shortcuts import render
from django.views.generic import TemplateView, CreateView, FormView, ListView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth import authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from .forms import PostCreateForm
from .models import Post
# Create your views here.
from .forms import SignupForm
class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'core/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user'] = self.request.user
        return context



class SecureView(LoginRequiredMixin, TemplateView):
    template_name = 'core/secure.html'


class SignupView(FormView):
    template_name = 'core/signup.html'
    form_class = SignupForm
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        user = form.save()

        username = form.cleaned_data['username']
        password = form.cleaned_data['password1']
        user = authenticate(self.request, username=username, password=password)
        if user:
            login(self.request, user)
        return super().form_valid(form)


class PostCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    template_name = 'core/post-create.html'
    form_class = PostCreateForm
    success_url = reverse_lazy('posts')
    permission_required = 'core.add_post'
    raise_exception = True

    def form_valid(self, form):
        form.instance.author = self.request.user 
        return super().form_valid(form)

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    success_url = reverse_lazy('posts')
    permission_required = 'core.delete_post'
    raise_exception = True

    def test_func(self):
        user = self.request.user
        author = self.get_object().author
        print('user :', user)
        print('author :', author)
        return user == author



class PostListView(ListView):
    template_name = 'core/post-list.html'
    model = Post
    context_object_name = 'posts'