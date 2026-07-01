from django.db import models
from ckeditor.fields import RichTextField

# Create your models here.

class SettingForm(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='logo/')
    banner = models.ImageField(upload_to='logo/')
    title = models.CharField(max_length=255)
    description = RichTextField(verbose_name="Description", config_name="default")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Créé le")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")
    
    class Meta:
        verbose_name = "Configuration du site"
        verbose_name_plural = "Configuration du site"

    def __str__(self):
        return self.name


class AllServices(models.Model):
    title = models.CharField(max_length=100)
    description = RichTextField(verbose_name="Description", config_name="default")
    image = models.ImageField(upload_to='Services/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Créé le")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")
    
    class Meta:
        verbose_name = "Fonctionnalité"
        verbose_name_plural = "Fonctionnalités"

    def __str__(self):
        return self.title
    
    
    