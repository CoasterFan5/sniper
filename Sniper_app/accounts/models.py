from django.db import models

class UserProfile(models.Model):
    user = models.OneToOneField("auth.User", on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    pfp_data = models.BinaryField(blank=True, null=True)

    def __str__(self):
        return f'<UserProfile: {self.user.username}>'
