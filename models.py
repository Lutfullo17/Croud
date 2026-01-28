from django.db import models
from reportlab.lib.colors import black


class Medicine(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    created_at = models.DateTimeField(null=True,  blank=True)
    experi_date = models.DateField()
    desc = models.TextField()

    def __str__(self):
        return self.title
