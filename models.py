from django.db import models
class Employees(models.Model):
    First_Name=models.CharField(max_length=25)
    Last_Name=models.CharField(max_length=25)
    Username=models.CharField(max_length=25)
    P1=models.CharField(max_length=17)
    P2=models.CharField(max_length=17)
    Mobile_Number=models.CharField(max_length=15)
    Email=models.CharField(max_length=25)
    def __str__(self):
        return self.First_Name+" "+self.Last_Name+" "+self.Username+" "+self.P1+" "+self.P2+" "+self.Mobile_Number+" "+self.Email





