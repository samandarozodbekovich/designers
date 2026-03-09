from django import forms
from apps.posts.models.post import Post


class PostForm(forms.ModelForm):
     
    class Meta:
        model = Post
        fields = ['title', 'content', 'image', 'category']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
        }

    
    def save(self, user=None, commit=True):
        post = super().save(commit=False)
        if user:
            post.user = user
        if commit:
            post.save()
        return post