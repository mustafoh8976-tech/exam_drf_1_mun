from django.db import models
from django.contrib.auth.models import User

TYPE = [
        ('Income','income'),
        ('Expance','expance')
    ]

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.DecimalField()
    
    def __str__(self):
        return self.balance
    
    
class Transaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    ammount = models.DecimalField()
    type = models.CharField(max_length=7, choices=TYPE)
    create_at = models.DateTimeField()
    
    def __str__(self):
        return self.title
    
    