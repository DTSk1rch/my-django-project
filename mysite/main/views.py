from django.shortcuts import render
from news.models import News

def home(request):
    latest_news = News.objects.all()[:3]
    return render(request, 'main/home.html', {'latest_news': latest_news})

def contacts(request):
    return render(request, 'main/contacts.html')