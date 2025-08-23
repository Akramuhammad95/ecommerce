from django.contrib import admin
from django.apps import apps

# Get all models from this app dynamically
shop_models = apps.get_app_config('shop').get_models()


for model in shop_models:
    admin.site.register(model)
    # Register each model with the admin site
user_models = apps.get_app_config('users').get_models()
for model in user_models:
    admin.site.register(model)
    # Register each model with the admin site
    

# Custom Admin Branding
admin.site.site_header = "E-Commerce Admin"
admin.site.site_title = "E-Commerce Admin Portal"
admin.site.index_title = "Welcome to E-Commerce Admin Portal"
