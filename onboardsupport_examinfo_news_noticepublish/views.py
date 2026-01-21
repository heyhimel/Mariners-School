from django.shortcuts import render
from django.http import JsonResponse
import json
from .celery_tasks import send_gmail_comments, send_gmail_newsletter
from onboardsupport_examinfo_news_noticepublish.models import *

# Create your views here.
# onboard support
def onboard_support(request):
    #banner data retrieve from db
    try:
        banner = onboardsupport_hero_banner_info.objects.latest("id")
    except:
        banner = False
    #support services name retrieve
    try:
        supports = onboardsupport_support_item_details.objects.all()
    except:
        supports = False
    return render(request,'onboard_support.html',
                  {
                      "banner":banner,
                      "supports":supports
                  })

# exam info
def exam_info(request):
    countries = examinfo_exam_country.objects.all()
    classes = examinfo_class_level.objects.all()
    return render(request,'exam_info_list.html',
                  {
                      'countries':countries,
                      'classes':classes
                  })
# exam info list,api data calling
def exam_info_list(request):
    exams = examinfo_exam_details_basic.objects.all().order_by("exam_application_start_date")
    data = []
    for exam in exams:
        data.append({
            "id": str(exam.id),
            "name": exam.exam_title,
            "country": exam.exam_country.country_name,
            "department": exam.department,
            "status": exam.exam_class.class_name,
            "examDate": exam.exam_taken_date.strftime("%Y-%m-%d"),
            "applicationStart": exam.exam_application_start_date.strftime("%Y-%m-%d"),
            "applicationEnd": exam.exam_application_end_date.strftime("%Y-%m-%d"),
            "examFee": exam.exam_fee,
            "examCenter": exam.exam_center,
        })
    # print(data)
    return JsonResponse(data,safe=False)

# exam info details
def exam_info_details(request,exam_id):
    # exam
    exam_basic_info = examinfo_exam_details_basic.objects.get(id=exam_id)
    # coc requirements for the exam
    try:
        coc_requirements = exam_basic_info.coc_requirement
    except:
        coc_requirements = False
    try:
        application_processes = exam_basic_info.all_application_process.all()
    except:
        application_processes = False
    # important note
    try:
        note = exam_basic_info.important_note
    except:
        note = False
    # faq
    try:
        faqs = exam_basic_info.all_faq.all()
    except:
        faqs = False
    # necessary pdf for this exam
    try:
        pdfs = exam_basic_info.exam_pdf
    except:
        pdfs = False

    return render(request,'exam_info_details.html',
                  {
                      "exam_basic_info":exam_basic_info,
                      "coc_requirements":coc_requirements,
                      "application_processes":application_processes,
                      "note":note,
                      "faqs":faqs,
                      "pdfs":pdfs,
                  })

# news
def news_info(request):
    # category find out
    category_news = news_category.objects.all()
    return render(request,'news.html',
                  {
                      'category_news':category_news
                  })

# news details 
def target_news_details(request,news_id):
    # news category
    news_categories = news_category.objects.all()
    # specific news
    target_news = news_details.objects.get(id=news_id)
    tags = target_news.tag.split(',')
    target_news.views_count += 1
    target_news.save()

    # popular news
    popular_news = news_details.objects.order_by("-views_count")[:4]

    # related news under the category
    related_news = news_details.objects.filter(
        category=target_news.category
    ).exclude(id=news_id).order_by('-publish_date')

    return render(request, 'news_details.html', {
        'news_categories': news_categories,
        'target_news': target_news,
        'tags': tags,
        'related_news': related_news,
        'popular_news': popular_news
    })

# news comment data save
def save_comments(request,news_id):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        news = news_details.objects.get(id=news_id)
        comment_obj = news_comments_people.objects.create(news = news,commentator_name = data["name"] ,commentator_email = data["email"],comment_details = data["description"])
        # gmail notification sending part
        background_task = send_gmail_comments.delay(comment_obj.id)
        return JsonResponse({"success": True, "message": "Saved successfully"})
    else:
        return JsonResponse({"success": False, "message": "Error!"})
    
# newsletter subscription
def save_newsletter_email(request):
    if request.method =="POST":
        data = json.loads(request.body.decode("utf-8"))
        newsletter_obj = newsletter_subscriber.objects.create(subscriber_email = data["email"])
        # gmail notification sending part
        background_task = send_gmail_newsletter.delay(newsletter_obj.id)
        return JsonResponse({"success": True, "message": "Saved successfully"})
    else:
        return JsonResponse({"success": False, "message": "Error!"})

