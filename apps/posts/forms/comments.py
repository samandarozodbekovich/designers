from apps.posts.models.comment import Comment
from django import forms


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        
    def save(self, user=None, post=None, commit=True):
        comment = super().save(commit=False)
        if user:
            comment.user = user
        if post:
            comment.post = post
        if commit:
            comment.save()
        return comment