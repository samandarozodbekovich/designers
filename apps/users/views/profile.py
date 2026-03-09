from django.views.generic import DetailView
from apps.users.models import User
from apps.posts.models.post import Post


class ProfileView(DetailView):
    model = User
    template_name = "users/profile.html"
    context_object_name = "profile_user"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile_user = self.get_object()
        context["posts"] = Post.objects.filter(user=self.get_object())
        return context