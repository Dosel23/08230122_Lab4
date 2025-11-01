from django.shortcuts import render
from .models import LearningJourney, AboutMe

def index(request):
    # display all journeys
    journeys = LearningJourney.objects.all().order_by('-date')
    return render(request, 'index.html', {'journeys': journeys})


def aboutMe(request):
    # get your AboutMe data (only one entry)
    about = AboutMe.objects.first()  # fetch the first record from Admin
    return render(request, 'aboutMe.html', {'about': about})
