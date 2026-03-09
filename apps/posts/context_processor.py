from .models import Post

def latest_posts(request):
    latest_posts = Post.objects.filter(is_approved=True).order_by('-created_at')[:5]
    return {'latest_posts': latest_posts}


def category_detail(request):
    from .models.category import Category
    category_detail = Category.objects.all()
    return {'category_detail': category_detail}