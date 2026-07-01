from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.

class ImagesWebsite(models.Model):
    about_img = models.ImageField(upload_to='ImgsHeader/', blank=True, null=True, verbose_name="Image section À propos")
    functionality_img = models.ImageField(upload_to='ImgsHeader/', blank=True, null=True, verbose_name="Image section Fonctionnalités")
    price_img = models.ImageField(upload_to='ImgsHeader/', blank=True, null=True, verbose_name="Image section Tarifs")
    contact_img = models.ImageField(upload_to='ImgsHeader/', blank=True, null=True, verbose_name="Image section Contact")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Créé le")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")
    
    class Meta:
        verbose_name = "Image entête"
        verbose_name_plural = "Images entêtes"
    
    def clean(self):
        """Pattern singleton : une seule fiche ImagesWebsite autorisée."""
        if not self.pk and ImagesWebsite.objects.exists():
            raise ValidationError(
                "Une seule fiche Images d'entête est autorisée. "
                "Modifiez l'enregistrement existant."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)


class TrustUs(models.Model):
    name = models.CharField(max_length=255, null=True, blank=True)
    price_img = models.ImageField(upload_to='TrustUs/', blank=True, null=True, verbose_name="Image section Tarifs")
    state = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Créé le")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")
    
    class Meta:
        verbose_name = "Image confiance"
        verbose_name_plural = "Images confiance"
