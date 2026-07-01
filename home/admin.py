# home/admin.py
from django.contrib import admin
from django.utils.html import format_html, mark_safe, strip_tags
from django.shortcuts import redirect
from django.urls import reverse

from .models import AllServices, SettingForm


# =====================================================
# Configuration du site (singleton)
# =====================================================
@admin.register(SettingForm)
class SettingFormAdmin(admin.ModelAdmin):
    list_display = ("name", "logo_thumbnail", "banner_thumbnail", "updated_at")
    list_display_links = ("name",)

    fieldsets = (
        ("Identité du site", {
            "fields": ("name", "logo", "logo_preview"),
        }),
        ("Bannière", {
            "fields": ("banner", "banner_preview"),
            "description": "Image principale (recommandé : 1920×600px).",
        }),
        ("Contenu", {
            "fields": ("title", "description"),
        }),
    )
    readonly_fields = ("logo_preview", "banner_preview")

    # --- Aperçus dans le formulaire ---
    @admin.display(description="Aperçu du logo")
    def logo_preview(self, obj):
        if obj.logo:
            return format_html(
                '<img src="{}" style="max-height:80px;max-width:200px;'
                'object-fit:contain;border:1px solid #ddd;border-radius:4px;'
                'padding:4px;background:#fff;" />',
                obj.logo.url
            )
        return mark_safe('<span style="color:#999;">Aucun logo</span>')

    @admin.display(description="Aperçu de la bannière")
    def banner_preview(self, obj):
        if obj.banner:
            return format_html(
                '<img src="{}" style="max-height:120px;max-width:100%;'
                'object-fit:cover;border:1px solid #ddd;border-radius:4px;" />',
                obj.banner.url
            )
        return mark_safe('<span style="color:#999;">Aucune bannière</span>')

    # --- Miniatures dans la liste ---
    @admin.display(description="Logo")
    def logo_thumbnail(self, obj):
        if obj.logo:
            return format_html(
                '<img src="{}" style="height:32px;width:32px;object-fit:contain;" />',
                obj.logo.url
            )
        return "—"

    @admin.display(description="Bannière")
    def banner_thumbnail(self, obj):
        if obj.banner:
            return format_html(
                '<img src="{}" style="height:32px;width:60px;object-fit:cover;'
                'border-radius:3px;" />',
                obj.banner.url
            )
        return "—"

    # --- Pattern singleton ---
    def has_add_permission(self, request):
        return not SettingForm.objects.exists()

    def changelist_view(self, request, extra_context=None):
        obj = SettingForm.objects.first()
        if obj:
            return redirect(reverse("admin:home_settingform_change", args=[obj.pk]))
        return super().changelist_view(request, extra_context)

    def has_delete_permission(self, request, obj=None):
        return False


# =====================================================
# Services
# =====================================================
@admin.register(AllServices)
class AllServicesAdmin(admin.ModelAdmin):
    # --- Liste ---
    list_display = (
        "logo_thumbnail",
        "title",
        "description_preview",
        "created_at",
        "updated_at",
    )
    list_display_links = ("title",)
    list_filter = ("created_at", "updated_at")
    search_fields = ("title", "description")
    date_hierarchy = "created_at"
    list_per_page = 15
    ordering = ("-created_at",)

    # --- Formulaire d'édition ---
    fieldsets = (
        ("Service", {
            "fields": ("title", "image", "image_preview"),
            "description": "Identité visuelle du service.",
        }),
        ("Description", {
            "fields": ("description",),
            "description": "Texte affiché sur la page des services (HTML autorisé).",
        }),
        ("Métadonnées", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
    readonly_fields = ("image_preview", "created_at", "updated_at")

    # --- Actions batch ---
    actions = ("duplicate_selected",)

    # --- Aperçu image dans le formulaire ---
    @admin.display(description="Aperçu du image")
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:120px;max-width:200px;'
                'object-fit:contain;border:1px solid #ddd;border-radius:4px;'
                'padding:4px;background:#fff;" />',
                obj.image.url
            )
        return mark_safe('<span style="color:#999;">Aucun image</span>')

    # --- Miniature image dans la liste ---
    @admin.display(description="image")
    def logo_thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:40px;width:40px;object-fit:contain;" />',
                obj.image.url
            )
        return "—"


    # --- Aperçu texte de la description (sans HTML) ---
    @admin.display(description="Description")
    def description_preview(self, obj):
        if not obj.description:
            return "—"
        text = strip_tags(obj.description).strip()
        if len(text) > 100:
            return text[:100] + "…"
        return text or "—"

    # --- Action : dupliquer des services ---
    @admin.action(description="📄 Dupliquer les services sélectionnés")
    def duplicate_selected(self, request, queryset):
        duplicated = 0
        for service in queryset:
            service.pk = None  # force la création d'un nouveau
            service.title = f"{service.title} (copie)"
            service.save()
            duplicated += 1
        self.message_user(request, f"{duplicated} service(s) dupliqué(s).")