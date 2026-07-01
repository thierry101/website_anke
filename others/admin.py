from django.contrib import admin
from django.utils.html import format_html, mark_safe

from django.shortcuts import redirect
from django.urls import reverse
# Register your models here.
# home/admin.py — ajoute à la fin de ton fichier

from .models import ImagesWebsite   # ⚠️ ajoute à ton import existant


@admin.register(ImagesWebsite)
class ImagesWebsiteAdmin(admin.ModelAdmin):
    # === Liste ===
    list_display = (
        "about_thumbnail",
        "functionality_thumbnail",
        "price_thumbnail",
        "contact_thumbnail",
        "updated_at",
    )

    # === Formulaire d'édition ===
    fieldsets = (
        ("Images d'entête des sections", {
            "fields": (
                ("about_img", "about_preview"),
                ("functionality_img", "functionality_preview"),
                ("price_img", "price_preview"),
                ("contact_img", "contact_preview"),
            ),
            "description": "Images affichées en entête de chaque section du site. "
                        "Recommandé : 1920×600px, format JPG/PNG.",
        }),
        ("Métadonnées", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
    readonly_fields = (
        "about_preview",
        "functionality_preview",
        "price_preview",
        "contact_preview",
        "created_at",
        "updated_at",
    )

    # === Aperçus dans le formulaire (grands) ===
    @admin.display(description="Aperçu")
    def about_preview(self, obj):
        return self._img_preview(obj.about_img, height=150)

    @admin.display(description="Aperçu")
    def functionality_preview(self, obj):
        return self._img_preview(obj.functionality_img, height=150)

    @admin.display(description="Aperçu")
    def price_preview(self, obj):
        return self._img_preview(obj.price_img, height=150)

    @admin.display(description="Aperçu")
    def contact_preview(self, obj):
        return self._img_preview(obj.contact_img, height=150)

    # === Miniatures dans la liste (petites) ===
    @admin.display(description="À propos")
    def about_thumbnail(self, obj):
        return self._img_thumb(obj.about_img)

    @admin.display(description="Fonctionnalités")
    def functionality_thumbnail(self, obj):
        return self._img_thumb(obj.functionality_img)

    @admin.display(description="Tarifs")
    def price_thumbnail(self, obj):
        return self._img_thumb(obj.price_img)

    @admin.display(description="Contact")
    def contact_thumbnail(self, obj):
        return self._img_thumb(obj.contact_img)

    # === Helpers partagés (factorisation) ===
    def _img_preview(self, img, height=150):
        """Aperçu grand format pour le formulaire d'édition."""
        if img:
            return format_html(
                '<img src="{}" style="max-height:{}px;max-width:100%;'
                'object-fit:cover;border:1px solid #ddd;border-radius:4px;" />',
                img.url, height
            )
        return mark_safe('<span style="color:#999;">Aucune image</span>')

    def _img_thumb(self, img):
        """Miniature pour la liste."""
        if img:
            return format_html(
                '<img src="{}" style="height:40px;width:60px;object-fit:cover;'
                'border-radius:3px;" />',
                img.url
            )
        return "—"

    # === Pattern singleton ===
    def has_add_permission(self, request):
        return not ImagesWebsite.objects.exists()

    def changelist_view(self, request, extra_context=None):
        obj = ImagesWebsite.objects.first()
        if obj:
            url_name = f"{obj._meta.app_label}_{obj._meta.model_name}_change"
            return redirect(reverse(f"admin:{url_name}", args=[obj.pk]))
        return super().changelist_view(request, extra_context)

    def has_delete_permission(self, request, obj=None):
        return False
    
    
# home/admin.py — ajoute à la fin de ton fichier

from .models import TrustUs   # ⚠️ ajoute à ton import existant


@admin.register(TrustUs)
class TrustUsAdmin(admin.ModelAdmin):
    # === Liste ===
    list_display = (
        "image_thumbnail",
        "name",
        "image_preview_link",
        "created_at",
        "updated_at",
    )
    list_display_links = ("name",)
    list_filter = ("created_at", "updated_at")
    search_fields = ("name",)
    date_hierarchy = "created_at"
    list_per_page = 20
    ordering = ("-created_at",)

    # === Formulaire d'édition ===
    fieldsets = (
        ("Image de confiance", {
            "fields": ("name", "price_img", "image_preview"),
            "description": "Logo ou image affiché dans la section "
                        "« Ils nous font confiance ».",
        }),
        ("Métadonnées", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
    readonly_fields = ("image_preview", "created_at", "updated_at")

    # === Actions batch ===
    actions = ("duplicate_selected",)

    # === Aperçu grand dans le formulaire ===
    @admin.display(description="Aperçu")
    def image_preview(self, obj):
        if obj.price_img:
            return format_html(
                '<img src="{}" style="max-height:150px;max-width:100%;'
                'object-fit:contain;border:1px solid #ddd;border-radius:4px;'
                'padding:4px;background:#fff;" />',
                obj.price_img.url
            )
        return mark_safe('<span style="color:#999;">Aucune image</span>')

    # === Miniature dans la liste ===
    @admin.display(description="Image")
    def image_thumbnail(self, obj):
        if obj.price_img:
            return format_html(
                '<img src="{}" style="height:40px;width:60px;object-fit:contain;" />',
                obj.price_img.url
            )
        return "—"

    # === Lien direct vers l'image (utile pour télécharger/partager) ===
    @admin.display(description="Lien")
    def image_preview_link(self, obj):
        if obj.price_img:
            return format_html(
                '<a href="{}" target="_blank" '
                'style="font-size:11px;color:#2563eb;">'
                '<i class="fas fa-external-link-alt"></i> Voir</a>',
                obj.price_img.url
            )
        return "—"

    # === Action : dupliquer ===
    @admin.action(description="📄 Dupliquer les images sélectionnées")
    def duplicate_selected(self, request, queryset):
        duplicated = 0
        for item in queryset:
            item.pk = None
            if item.name:
                item.name = f"{item.name} (copie)"
            # price_img est un ImageField — il faut copier le fichier physiquement
            from django.core.files import File
            import os
            if item.price_img:
                item.price_img.save(
                    os.path.basename(item.price_img.name),
                    File(item.price_img),
                    save=False
                )
            item.save()
            duplicated += 1
        self.message_user(request, f"{duplicated} image(s) dupliquée(s).")

