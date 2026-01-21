from django.contrib import admin
from onboardsupport_examinfo_news_noticepublish.models import *
# Register your models here.
# onboard support
admin.site.register(onboardsupport_hero_banner_info)
admin.site.register(onboardsupport_support_item_details)
# exam info
admin.site.register(examinfo_hero_banner_info)
admin.site.register(examinfo_exam_country)
admin.site.register(examinfo_class_level)
admin.site.register(examinfo_exam_details_basic)
admin.site.register(examinfo_exam_details_application_form_link)
admin.site.register(examinfo_exam_details_coc_requirements_eligibility_criteria_others_qualifications)
admin.site.register(examinfo_exam_details_application_process)
admin.site.register(examinfo_exam_details_important_note_general)
admin.site.register(examinfo_exam_details_faq_answer)
admin.site.register(examinfo_exam_details_download_documents)
# news
admin.site.register(news_category)
@admin.register(news_details)
class NewsDetailsAdmin(admin.ModelAdmin):
    list_display = ("actual_title", "category", "publish_date")
    search_fields = ("short_title","category","tag","designation_news_writer")
    list_filter = ("publish_date","views_count","category") # here the views_count will place
admin.site.register(news_comments_people)
admin.site.register(newsletter_subscriber)
