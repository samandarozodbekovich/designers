from datetime import timedelta
from django.utils import timezone
from django.views.generic import ListView
from apps.posts.models import Post, Tag
from apps.posts.models.category import Category
from django.db.models import Count

class HomeView(ListView):
    model = Post
    template_name = 'home.html'
    context_object_name = 'posts'

    def get_queryset(self):
        queryset = Post.objects.filter(is_approved=True).order_by('-created_at')
        filter_type = self.request.GET.get('filter')
        if filter_type == 'popular':
            return queryset.order_by('-hit_count_generic__hits')
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['latest_one'] = Post.objects.filter(is_approved=True).order_by('-created_at').first()
        context['top_story'] = Post.objects.filter(is_approved=True).order_by('-created_at')[1:2].first()
        context['tags'] = Tag.objects.all()
        context['popular_posts'] = Post.objects.filter(is_approved=True).order_by('-hit_count_generic__hits')[:5]
        context['latest_posts'] = Post.objects.filter(is_approved=True).order_by('-created_at')[1:6]
        context['categories'] = Category.objects.all()
        context['most_commented_posts'] = Post.objects.filter(is_approved=True)\
            .annotate(comments_count=Count('comments'))\
            .order_by('-comments_count')[:6]
            
        now = timezone.now()

        last_week = now - timedelta(days=7)
        context['weekly_popular'] = Post.objects.filter(is_approved=True, created_at__gte=last_week)\
            .annotate(num_hits=Count('hit_count_generic'))\
            .order_by('-num_hits')[:5]

        last_month = now - timedelta(days=30)
        context['monthly_popular'] = Post.objects.filter(is_approved=True, created_at__gte=last_month)\
            .annotate(num_hits=Count('hit_count_generic'))\
            .order_by('-num_hits')[:5]

        context['recommended_posts'] = Post.objects.filter(is_approved=True).order_by('?')[:5]
        
        return context