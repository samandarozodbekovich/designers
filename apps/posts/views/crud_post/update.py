from django.views.generic import UpdateView
from django.urls import reverse, reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from apps.posts.forms import PostForm
from apps.posts.models.post import Post


class UpdatePostView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = "crud/create.html"
    
    def get_success_url(self):
        return reverse('profile', kwargs={'pk': self.request.user.pk})
    
    def form_valid(self, form):
        return super().form_valid(form)
    
    def test_func(self):
        post = self.get_object()
        
        return post.user is not None and self.request.user == post.user