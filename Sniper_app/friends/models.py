from django.db import models

# Create your models here.

from accounts.models import UserProfile

class Friendship(models.Model):
    PENDING = "pending"
    ACCEPTED = "accepted"
    DECLINED = "declined"
    BLOCKED = "blocked"
    STATUS_CHOICES = [
        (PENDING, "Pending"),
        (ACCEPTED, "Accepted"),
        (DECLINED, "Declined"),
        (BLOCKED, "Blocked"),
    ]

    from_user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="sent_requests")
    to_user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="received_requests")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("from_user", "to_user")

    def __str__(self):
        return f"<Friendship Object: {self.from_user} -> {self.to_user} ({self.status})>"