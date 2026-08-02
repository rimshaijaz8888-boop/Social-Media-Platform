 
from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    image = models.ImageField(
            upload_to="post_images/",
            blank=True,
            null=True
        )
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name="liked_posts", blank=True)
    
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

         
class Notification(models.Model):
        user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

        sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="sent_notifications"
    )

        message = models.CharField(max_length=255)

        created_at = models.DateTimeField(auto_now_add=True)

        is_read = models.BooleanField(default=False)

        def __str__(self):
          return self.message
    