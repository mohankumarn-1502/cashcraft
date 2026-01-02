from django.db import models

class Transaction (models.Model):
    TYPE_CHOICE =(('income','Income'),('expense','Expense'))   
    type = models. CharField(max_length=10,choices = TYPE_CHOICE)
    amount = models.PositiveIntegerField()
    category = models.CharField(max_length=50)
    date = models.DateField()
    