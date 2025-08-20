from django.db import models
from django.utils.translation import ugettext_lazy as _



class Product(models.Model):
    titel = models.CharField( max_length=50)

    price = models.DecimalField(max_digits=10, decimal_places=2) 

    def __str__(self):
        return self.title
    



class Category(models.Model):
    parent = models.ForeignKey('self', verbose_name='parent', blank=True, null=True, on_delete=models.CASCADE)
    titel = models.CharField(max_length=300)
    description = models.TextField(blank=True)
    avatar = models.ImageField( blank=True, upload_to='categories')
    is_enable = models.BooleanField(default=True)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)


      
            


class File(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    file = models.FileField(upload_to='media_files/') # This field handles all file types
    file_type = models.CharField(max_length=50) # To distinguish between audio, video, pdf
