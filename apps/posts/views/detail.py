from django.views.generic import DetailView
from hitcount.views import HitCountDetailView

from apps.posts.forms import comments
from ..models.post import Post

class PostDetailView(HitCountDetailView):

    model = Post
    template_name = 'detail-page.html'
    context_object_name = 'post'
    count_hit = True
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['all_comments'] = self.object.comments.all().order_by('-created_at')
        context['comment_form'] = comments.CommentForm()
        return context
    
    