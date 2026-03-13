from django.db import models
from users.models import User

class Task(models.Model):

    STATUS_CHOICES = (
        ('todo','Todo'),
        ('progress','In Progress'),
        ('done','Done')
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='todo'
    )

    user = models.ForeignKey(User,on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)