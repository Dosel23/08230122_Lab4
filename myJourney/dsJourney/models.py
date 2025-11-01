# models.py
from django.db import models   # Import Django's built-in model system to create database tables


# Model 1: LearningJourney
# This model stores each of your learning experiences — title, what you learned, and date.
class LearningJourney(models.Model):
    title = models.CharField(max_length=100)   # A short title for each learning update
    description = models.TextField()           # A detailed explanation of what i have learned
    date = models.DateField(auto_now_add=True) # Automatically stores the date when the entry was added

    # This method defines how each entry will appear (by title) in the Admin panel
    def __str__(self):
        return self.title


# Model 2: AboutMe
# This model stores my personal information for the About Me page.
class AboutMe(models.Model):
    name = models.CharField(max_length=100)      # My full name
    degree = models.CharField(max_length=100)    # My academic degree 
    college = models.CharField(max_length=150)   # The name of my college 
    dzongkhag = models.CharField(max_length=150) # My home Dzongkhag or place
    hobbies = models.TextField()                 # My hobbies or interests
    description = models.TextField()             # A short personal description or biography

    class Meta:
        verbose_name = "About Me"          # Singular name in admin
        verbose_name_plural = "About Me"   # Prevents Django from adding "s"


    # This makes my name to show up clearly in the Admin panel
    def __str__(self):
        return self.name
