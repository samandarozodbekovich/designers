from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView
from apps.posts.models import Post
from apps.posts.models.category import Category

class CategoryDetailView(ListView):
    model = Post
    template_name = 'pages/category_detail.html'
    context_object_name = 'posts'
    paginate_by = 10  # Sahifalash uchun

    def get_queryset(self):
        self.category = get_object_or_404(Category, id=self.kwargs['pk'])
        return Post.objects.filter(category=self.category, is_approved=True).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.category
        return context