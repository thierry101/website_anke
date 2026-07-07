from django.db import models

# Create your models here.

class ContactAbout(models.Model):
    email = models.EmailField(max_length=200)
    phone = models.CharField(max_length=20)
    facebook = models.URLField(max_length=200, blank=True, null=True)
    whatsapp = models.URLField(max_length=200, blank=True, null=True)
    tiktok = models.URLField(max_length=200, blank=True, null=True)
    canal_whatsapp = models.URLField(max_length=200, blank=True, null=True)
    catalogue = models.FileField(upload_to='catalogue/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Créé le")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")
    
    class Meta:
        verbose_name = "Contact et à propos"
        verbose_name_plural = "Contact et à propos"
    

class Message(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=200)
    phone = models.CharField(max_length=25)
    read_or_not = models.BooleanField(default=False)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Reçu le")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")

    class Meta:
        verbose_name = "Message"
        verbose_name_plural = "Messages"
        ordering = ("read_or_not", "-created_at")  # ⚠️ non lus d'abord, puis plus récents

    def __str__(self):
        return f"{self.name} — {self.created_at:%d/%m/%Y %H:%M}"
    

