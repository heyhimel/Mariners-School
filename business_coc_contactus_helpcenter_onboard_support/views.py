from django.shortcuts import render
from django.http import JsonResponse
import json
from .celery_tasks import send_gmail, send_gmail_contactus, send_gmail_helpcenter, send_gmail_business
from .models import *

# Create your views here.
# coc page
def coc(request):
    #banner data retrieve from db
    try:
        banner = coc_hero_banner_info.objects.latest("id")
    except:
        banner = False
    #coc services name retrieve
    try:
        services = coc_services_name_details.objects.all()
    except:
        services = False
    # extra section for more info to present in page
    try:
        extra_info = coc_additional_section.objects.latest("id")
        extra_info_bullet = extra_info.bullet_point.splitlines()
    except:
        extra_info = False
        extra_info_bullet = False
    return render(request,'coc_new.html',
                  {
                      "banner":banner,
                      "services":services,
                      "extra_info":extra_info,
                      "extra_info_bullet":extra_info_bullet
                  })

# coc contact form info save
def coc_save_contact_info(request):
    if request.method == 'POST':
        data = json.loads(request.body.decode("utf-8"))
        # data save to database
        contact_people_obj = coc_contacted_people_for_coc_assistance.objects.create(
            name = data["fullName"],
            email = data["email"],
            contact_platform = data["contactPlatform"]+": "+data["contact"],
            social_media_profile_link = data["socialMedia"],
            mariner_department = data["department"],
            subject_of_contact = data["subject"],
            service_asked_for = data["services"],
            detailed_message_from_user = data["message"]
        )
        print(contact_people_obj)
        # gmailnotification sending part
        background_task = send_gmail.delay(contact_people_obj.id)

        return JsonResponse({"success": True, "message": "COC Contact saved successfully"})
    else:
        return JsonResponse({"success": False, "message": "Data not found or saved"})

# contact us page
def contact_us(request):
    #banner data retrieve from db
    try:
        banner = contactus_hero_banner_info.objects.latest("id")
    except:
        banner = False
    #contact method and social link retrieve
    try:
        contacts = contactus_contact_method_and_social_link.objects.latest("id")
    except:
        contacts = False
    # extra section for more info to present in page
    try:
        office_info = contactus_office_information.objects.latest("id")
        if office_info.office_address:
            addresses = office_info.office_address.splitlines()
        if office_info.office_hours:
            office_hour = office_info.office_hours.splitlines()
    except:
        office_info = False
        addresses = False
        office_hour = False
    # FAQ data retreive and answer.
    try:
        faqs = contactus_faq_and_answer.objects.all()
    except:
        faqs = False
    return render(request,'contact_us.html',
                  {
                      "banner":banner,
                      "contacts":contacts,
                      "office_info":office_info,
                      "addresses":addresses,
                      "office_hour":office_hour,
                      "faqs":faqs
                  })

# contact form data collect and save to database
def contactus_form_data_save(request):
    if request.method == 'POST':
        data = json.loads(request.body.decode("utf-8"))
        # print(data)
        contact_people_obj = contactus_list_of_contacted_people.objects.create(
            full_name = data["name"],
            email_address = data["email"],
            phone_number = data["phone"],
            social_media_profile_link = data["social_profile_link"],
            subject = data["subject"],
            detailed_message = data["message"]
        )

        # gmail notification sending part
        background_task = send_gmail_contactus.delay(contact_people_obj.id)
        return JsonResponse({"success": True, "message": "Contact saved successfully"})
    else:
        return JsonResponse({"success": False, "message": "something went wrong"})
    
# help center page
def help_center(request):
    # hero banner info 
    try:
        banner = help_center_hero_banner_info.objects.latest("id")
    except:
        banner = False
    return render(request,'help_center.html',
                  {
                      'banner':banner
                  })

# help center form data collect and save to database
def help_center_form_data_save(request):
    if request.method == 'POST':
        data = json.loads(request.body.decode("utf-8"))
        # print(data)
        contact_people_obj = help_center_list_of_contacted_people.objects.create(
            full_name = data["name"],
            rank = data["rank"],
            age = data["age"],
            have_account = data["have_account"],
            email_address = data["email"],
            phone_number = data["phone"],
            detailed_message = data["message"]
        )

        # gmail notification sending part
        background_task = send_gmail_helpcenter.delay(contact_people_obj.id)
        return JsonResponse({"success": True, "message": "Contact saved successfully"})
    else:
        return JsonResponse({"success": False, "message": "something went wrong"})
    
# business page
def business(request):
    # hero banner info 
    try:
        banner = business_hero_banner_info.objects.latest("id")
    except:
        banner = False
    # expert team member 
    try:
        team_members = business_expert_team_member.objects.all()
    except:
        team_members = False
    # certification and accreditations
    try:
        certifications = business_teams_certification_and_accreditations.objects.all()
    except:
        certifications = False
    # why choose team
    try:
        choose_our_team = business_why_choose_our_team.objects.all()
    except:
        choose_our_team = False
    # business service item
    try:
        service_data = []

        service_items = business_service_item.objects.all()
        for item in service_items:
            icons = item.service_highlight_icon.splitlines()
            texts = item.service_highlight.splitlines()
            combined = list(zip(icons, texts))  # icon-text pair তৈরি হবে
            service_data.append({
                "item": item,
                "highlights": combined
            })
    except:
        service_data = False
    return render(request,'business.html',
                  {
                      "banner":banner,
                      "team_members":team_members,
                      "certifications":certifications,
                      "service_data":service_data,
                      "choose_our_team":choose_our_team
                      
                  })

# help center form data collect and save to database
def business_form_data_save(request):
    if request.method == 'POST':
        data = json.loads(request.body.decode("utf-8"))
        # print(data)
        contact_people_obj = business_list_of_contacted_people.objects.create(
            business_type = data["businessType"],
            company_or_institue_name = data["name"],
            company_or_institue_location = data["place"],
            phone_number = data["phone"],
            email_address = data["email"],
            page_or_website_link = data["socialOrWebsite"],
            detailed_message = data["comments"]
        )

        # gmail notification sending part
        background_task = send_gmail_business.delay(contact_people_obj.id)
        return JsonResponse({"success": True, "message": "Contact saved successfully"})
    else:
        return JsonResponse({"success": False, "message": "something went wrong"})
    