from django.shortcuts import render
from .models import *

# Create your views here.
def home(request):
    return render(request,'homepage.html')

def knowledge_center_document(request):
    # ebook data
    ebooks_deck = ebook_document.objects.filter(department='deck')
    ebooks_engine = ebook_document.objects.filter(department='engine')
    
    # manuals data
    manuals_deck = manual_document.objects.filter(department='deck')
    manuals_engine = manual_document.objects.filter(department='engine')

    # handnotes data
    handnotes_deck = handnotes_document.objects.filter(department='deck')
    handnotes_engine = handnotes_document.objects.filter(department='engine')

    # technical information data
    technicals_deck = tenchnical_information_document.objects.filter(department='deck')
    technicals_engine = tenchnical_information_document.objects.filter(department='engine')

    # technical warnings data
    warnings_deck = tenchnical_warnings_document.objects.filter(department='deck')
    warnings_engine = tenchnical_warnings_document.objects.filter(department='engine')

    # maintenance videos data data
    videos_deck = maintenance_videos_document.objects.filter(department='deck')
    videos_engine = maintenance_videos_document.objects.filter(department='engine')
    return render(request,'knowledge_center_page.html',
                  {'ebooks_deck':ebooks_deck,
                   'ebooks_engine':ebooks_engine,
                   'manuals_deck':manuals_deck,
                   'manuals_engine':manuals_engine,
                   'handnotes_deck':handnotes_deck,
                   'handnotes_engine':handnotes_engine,
                   'technicals_deck':technicals_deck,
                   'technicals_engine':technicals_engine,
                   'warnings_deck':warnings_deck,
                   'warnings_engine':warnings_engine,
                   'videos_deck':videos_deck,
                   'videos_engine':videos_engine
                   })

# about us
def about_us(request):
    return render(request,'about_us.html')
