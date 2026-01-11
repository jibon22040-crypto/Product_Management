from django.db import models

# Create your models here.
class Product_Model(models.Model):
    Name = models.CharField(max_length=100,null=True)
    Description = models.TextField(null=True)
    Price = models.PositiveIntegerField(null=True)
    Production_Date = models.DateField(null=True)
    Create_at = models.DateField(auto_now_add=True,null=True)
    Image = models.ImageField(upload_to="Picture",null=True)
    
    def __str__(self):
        return self.Name
    