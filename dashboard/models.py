from django.db import models
from django.db.models.functions import Lower

# Create your models here.
class Monitor(models.Model):
    MONITOR_TYPES=[
        ('websites','Websites'),
        ('api','API'),
    ]
    name=models.CharField(max_length=100)
    url=models.URLField()
    monitor_type=models.CharField(max_length=10,choices=MONITOR_TYPES)
    is_active=models.BooleanField(default=True)
    check_interval=models.PositiveIntegerField(default=300)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
class Meta:
    constraints = [
        models.UniqueConstraint(
            Lower('name'),
            Lower('url'),
            name='unique_monitor_name_url_ci'
        )
    ]