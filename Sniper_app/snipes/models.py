from accounts.models import UserProfile
from django.db import models


# Create your models here.
class Snipe(models.Model):
    creator = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    recipient = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name="+"
    )
    image_data = models.BinaryField()
