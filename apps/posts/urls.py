from django.urls import path

from apps.posts.views.add_comment import AddCommentView

from .views import HomeView, CreatePostView, UpdatePostView,DeletePostView, PostDetailView, SearchResultsView, CategoryDetailView

app_name = 'posts'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('post/create/', CreatePostView.as_view(), name='create_post'),
    path('post/update/<int:pk>/', UpdatePostView.as_view(), name='update_post'),
    path('post/delete/<int:pk>/', DeletePostView.as_view(), name='delete_post'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('post/search/', SearchResultsView.as_view(), name='search_results'),
    path('post/<int:post_id>/comment/', AddCommentView.as_view(), name='add_comment'),
    path('category/<int:pk>/', CategoryDetailView.as_view(), name='category_detail'),
]