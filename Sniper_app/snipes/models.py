from django.db import models

# Create your models here.
class UserProfile(models.Model):
    creator = models.ForeignKey(to: accounts.us)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username
