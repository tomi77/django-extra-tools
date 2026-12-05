import django

if django.VERSION < (3, 2):
    default_app_config = 'django_extra_tools.auth.view_permissions.apps.ViewPermissionsConfig'
