from django.contrib import admin

from contactAbout.models import ContactAbout
from django.conf import settings
from django.contrib import messages
from django.utils.html import format_html, mark_safe

from .models import Message   # ⚠️ ajoute à ton import

# Register your models here.

@admin.register(ContactAbout)
class ContactAboutAdmin(admin.ModelAdmin):
    list_display = ("email", "phone", "updated_at")
    readonly_fields = ("created_at", "updated_at")

    def has_add_permission(self, request):
        return not ContactAbout.objects.exists()


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    # === Liste ===
    list_display = (
        "status_badge",      # pastille rouge/verte (remplace read_or_not)
        "name",
        "email_link",        # email cliquable (mailto)
        "phone",
        "message_preview",   # extrait du message
        "created_at",
    )
    list_display_links = ("name",)
    list_filter = ("read_or_not", "created_at")
    search_fields = ("name", "email", "phone", "message")
    date_hierarchy = "created_at"
    list_per_page = 25
    show_full_result_count = False

    # === Formulaire d'édition ===
    fieldsets = (
        ("Expéditeur", {
            "fields": ("name", "email", "phone"),
            "description": "Coordonnées du contact qui a envoyé le message.",
        }),
        ("Message", {
            "fields": ("message",),
            "description": "Contenu du message envoyé via le formulaire de contact.",
        }),
        ("Suivi", {
            "fields": ("read_or_not", "created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
    readonly_fields = ("created_at", "updated_at", "name", "email", "phone", "message")

    # === Actions batch ===
    actions = ("mark_as_read", "mark_as_unread", "reply_by_email", "delete_selected_messages")

    # === Pastille de statut (lu/non-lu) ===
    @admin.display(description="Statut", ordering="read_or_not")
    def status_badge(self, obj):
        """Affiche une pastille colorée : rouge si non lu, verte si lu."""
        if obj.read_or_not:
            return mark_safe(
                '<span style="background:#10b981;color:white;padding:3px 10px;'
                'border-radius:12px;font-size:10px;font-weight:600;">LU</span>'
            )
        return mark_safe(
            '<span style="background:#ef4444;color:white;padding:3px 10px;'
            'border-radius:12px;font-size:10px;font-weight:600;">NOUVEAU</span>'
        )

    # === Email cliquable ===
    @admin.display(description="Email", ordering="email")
    def email_link(self, obj):
        if obj.email:
            return format_html(
                '<a href="mailto:{}?subject=Re: Votre message sur {}&body=Bonjour {},%0D%0A%0D%0A'
                'Merci pour votre message.%0D%0A%0D%0A" '
                'style="color:#2563eb;">{}</a>',
                obj.email,
                getattr(settings, "SITE_NAME", "notre site"),
                obj.name,
                obj.email,
            )
        return "—"

    # === Extrait du message ===
    @admin.display(description="Message")
    def message_preview(self, obj):
        if not obj.message:
            return "—"
        text = obj.message.strip()
        if len(text) > 80:
            return text[:80] + "…"
        return text or "—"

    # === Actions batch ===
    @admin.action(description="✅ Marquer comme lus")
    def mark_as_read(self, request, queryset):
        updated = queryset.filter(read_or_not=False).update(read_or_not=True)
        self.message_user(request, f"{updated} message(s) marqué(s) comme lu(s).")

    @admin.action(description="📭 Marquer comme non lus")
    def mark_as_unread(self, request, queryset):
        updated = queryset.filter(read_or_not=True).update(read_or_not=False)
        self.message_user(request, f"{updated} message(s) marqué(s) comme non lu(s).")

    @admin.action(description="📧 Préparer une réponse par email")
    def reply_by_email(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(
                request,
                "Sélectionnez un seul message pour répondre par email.",
                level=messages.WARNING,
            )
            return
        msg = queryset.first()
        if not msg.read_or_not:
            msg.read_or_not = True
            msg.save(update_fields=["read_or_not", "updated_at"])
        self.message_user(
            request,
            format_html(
                'Réponse à {} — <a href="mailto:{}?subject=Re: Votre message'
                '&body=Bonjour {},%0D%0A%0D%0A">Cliquez ici pour ouvrir votre '
                'client mail →</a>',
                msg.name,
                msg.email,
                msg.name,
            ),
        )

    @admin.action(description="🗑️ Supprimer les messages sélectionnés")
    def delete_selected_messages(self, request, queryset):
        count = queryset.count()
        queryset.delete()
        self.message_user(request, f"{count} message(s) supprimé(s).")

    # === Marquer comme lu automatiquement à l'ouverture ===
    def change_view(self, request, object_id, form_url="", extra_context=None):
        """Quand on ouvre un message, le marquer comme lu automatiquement."""
        try:
            obj = Message.objects.get(pk=object_id)
            if obj and not obj.read_or_not:
                obj.read_or_not = True
                obj.save(update_fields=["read_or_not", "updated_at"])
        except Message.DoesNotExist:
            pass
        return super().change_view(request, object_id, form_url, extra_context)

    # === Restreindre les permissions : pas d'ajout manuel ===
    def has_add_permission(self, request):
        return False  