from django.contrib import admin
from .models import *
# Register your models here.

#coc section
admin.site.register(coc_hero_banner_info)
admin.site.register(coc_services_name_details)
admin.site.register(coc_additional_section)
# Custom admin for contacted_people_for_coc_assistance
@admin.register(coc_contacted_people_for_coc_assistance)
class ContactedPeopleForCocAssistanceAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "subject_of_contact", "mariner_department", "message_date")
    search_fields = ("id", "email", "name")  # এখানে সার্চ ফিল্ড সেট করা হয়েছে
    list_filter = ("mariner_department", "message_date")  # ফিল্টার করতে পারবেন


# contact us section
admin.site.register(contactus_hero_banner_info)
admin.site.register(contactus_contact_method_and_social_link)
admin.site.register(contactus_office_information)
admin.site.register(contactus_faq_and_answer)
# custom admin for contact form data
@admin.register(contactus_list_of_contacted_people)
class ContactFormPeople(admin.ModelAdmin):
    list_display = ("id","full_name","email_address","subject")
    search_fields = ("id", "email_address", "full_name","phone_number")
    list_filter = ("date_time","id", "full_name","email_address")


# help center page section
admin.site.register(help_center_hero_banner_info)
# custom admin for business contact form data
@admin.register(help_center_list_of_contacted_people)
class HelpcenterContactFormPeople(admin.ModelAdmin):
    list_display = ("id","full_name","rank","email_address")
    search_fields = ("id", "email_address", "full_name","phone_number")
    list_filter = ("date_time","id", "full_name","email_address")


# business section
admin.site.register(business_hero_banner_info)
# custom admin for business contact form data
@admin.register(business_list_of_contacted_people)
class BusinessContactFormPeople(admin.ModelAdmin):
    list_display = ("id","company_or_institue_name","email_address","business_type")
    search_fields = ("id", "email_address", "company_or_institue_name","phone_number")
    list_filter = ("date_time","id", "business_type","email_address")
admin.site.register(business_expert_team_member)
admin.site.register(business_teams_certification_and_accreditations)
admin.site.register(business_why_choose_our_team)
admin.site.register(business_service_item)