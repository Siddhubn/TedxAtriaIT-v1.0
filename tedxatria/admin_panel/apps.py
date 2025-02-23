from django.apps import AppConfig

class AdminPanelConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "admin_panel"  # Ensure the new name matches the folder name
