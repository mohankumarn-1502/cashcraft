from django.db import models
from django.contrib.auth.models import User

class Transaction (models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    TYPE_CHOICE =(('income','Income'),('expense','Expense'))   
    type = models. CharField(max_length=10,choices = TYPE_CHOICE)
    amount = models.PositiveIntegerField()
    category = models.CharField(max_length=50)
    date = models.DateField()
    