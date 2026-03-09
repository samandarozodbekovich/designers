from django.views.generic import ListView
from django.db.models import Q

from apps.posts.models.post import Post


class SearchResultsView(ListView):
    model = Post
    template_name = 'pages/search_results.html'
    context_object_name = 'posts'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return self.model.objects.filter(
                Q(title__icontains=query) | Q(content__icontains=query)
                )
        return self.model.objects.none()