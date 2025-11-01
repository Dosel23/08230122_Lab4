from django.contrib import admin
from .models import LearningJourney, AboutMe

# Register both models so you can edit them from Admin Panel
admin.site.register(LearningJourney)
admin.site.register(AboutMe)
