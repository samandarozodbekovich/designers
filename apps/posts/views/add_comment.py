from django.shortcuts import redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from apps.posts.forms import comments
from apps.posts.models.post import Post

class AddCommentView(LoginRequiredMixin, View):
    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)
        form = comments.CommentForm(request.POST)
        
        if form.is_valid():
            # Siz yozgan formadagi save metodini ishlatamiz
            form.save(user=request.user, post=post)
            
        return redirect('posts:post_detail', pk=post.id)