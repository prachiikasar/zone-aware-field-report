from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = ( 
         ('FE', 'Field Engineer'),
         ('SUP', 'Supervisor'),
      )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=3, choices=ROLE_CHOICES)
    zone = models.ForeignKey('Zone', null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):  
        return f"{self.user.username}'s Profile"


class Zone(models.Model):
    name = models.CharField(max_length=100)
    min_latitude = models.FloatField()
    max_latitude = models.FloatField()
    min_longitude = models.FloatField()
    max_longitude = models.FloatField()

    def contains(self, lat, lng):
        return (
            self.min_latitude <= lat <= self.max_latitude and
            self.min_longitude <= lng <= self.max_longitude
        )

    def __str__(self):
        return self.name

class FieldReport(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    latitude = models.FloatField()
    longitude = models.FloatField()

    zone = models.ForeignKey(Zone, on_delete=models.CASCADE)
    submitted_by = models.ForeignKey(User, on_delete=models.CASCADE)

    submitted_at = models.DateTimeField(auto_now_add=True)
    is_risky = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')

