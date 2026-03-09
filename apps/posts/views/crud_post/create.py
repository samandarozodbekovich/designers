from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin

from apps.posts.models.post import Post
from apps.posts.forms import PostForm


class CreatePostView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = "crud/create.html"
    
    def get_success_url(self):
        return reverse('profile', kwargs={'pk': self.request.user.pk})
        
    def form_valid(self, form):
        
        if self.request.user.is_authenticated:
            form.instance.user = self.request.user
            return super().form_valid(form)
        
        else:
            return self.form_invalid(form)