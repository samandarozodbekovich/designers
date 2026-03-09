from django.urls import reverse, reverse_lazy
from django.views.generic import DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from apps.posts.models.post import Post


class DeletePostView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'crud/delete.html'
    
    def get_success_url(self):
        return reverse('profile', kwargs={'pk': self.request.user.pk}) 
    
    def test_func(self):
        post = self.get_object()
        if self.request.user.is_superuser:
            return True

        return post.user is not None and self.request.user == post.user