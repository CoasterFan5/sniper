from accounts.models import UserProfile
from django.db import models
from django.utils import timezone


# Create your models here.
class Snipe(models.Model):
    creator = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    recipient = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name="+"
    )
    created = models.DateTimeField(default=timezone.now)
    image_data = models.BinaryField(blank=True, null=True)

    def __str__(self):
        return f"<Snipe Object by:{self.creator} target:{self.recipient}>"
