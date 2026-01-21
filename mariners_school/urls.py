"""
URL configuration for mariners_school project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from knowledge_center.views import knowledge_center_document,home,about_us
from business_coc_contactus_helpcenter_onboard_support.views import *
from onboardsupport_examinfo_news_noticepublish.views import *
from accounts.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='homepage'),
    path("ckeditor5/", include('django_ckeditor_5.urls')),
    # maintain all document of knowledge_center page and about us
    path('all_knowledge_document/',knowledge_center_document,name='knowledge_center_page'),
    # about us
    path('about_us/',about_us,name='about_page'),
    # business_coc_contactus_helpcenter_onboard_support page
    # coc 
    path('certificate_of_competency/',coc,name='coc_page'),
    path('api/coc_save/',coc_save_contact_info,name='coc_contact_save_page'),
    # contact us
    path('contact/',contact_us,name="contact_page"),
    path('api/contact_form_save/',contactus_form_data_save,name="contact_form_save_page"),
    # help center
    path('help_center/',help_center,name="help_center_page"),
    path('api/help_center_form_save/',help_center_form_data_save,name="help_center_form_save_page"),
    # business
    path('business/',business,name="business_page"),
    path('api/business_form_save/',business_form_data_save,name="business_form_save_page"),
    # onboardsupport_examinfo_news_noticepublish
    # onboard support
    path('onboard_support/',onboard_support,name="onboard_support_page"),
    # exam info
    path('exam_info_list/',exam_info,name="exam_info_page"),
    path('exam_details/<str:exam_id>/',exam_info_details,name="exam_details_page"),
    path('api/exam_list/',exam_info_list,name="exam_list_page"),
    # news 
    path('all_latest_news/',news_info,name="news_page"),
    path('news_details/<uuid:news_id>/',target_news_details,name="news_details_page"),
    path('api/comments_form_save/<uuid:news_id>/',save_comments,name="comments_save_page"),
    path('api/newsletter_form_save/',save_newsletter_email,name="newsletter_save_page"),
    # accounts & user section
    path('authenticate/',sign_login_verification,name="sign_login_page"),
    path('api/signup/',signup,name="signup_page"),
    # django allauth
    # path('accounts/password/reset/key/<str:key>/',custom_password_reset_confirm, name='account_reset_password_from_key'),# password reset
    path('accounts/confirm-email/<key>/', custom_confirm_email, name='account_confirm_email'),# custom email confirmation.this line should be use in top
    path('accounts/', include('allauth.urls')),
    path('api/login/',login_view,name="login_page"),
    path('api/password_reset_confirmation_mail/',password_reset_email_send_view,name="pass_reset_email_send_page"),
    # path('api/password_reset/',api_password_reset,name="pass_reset_page"),
    path("api/chat/",ai_chat,name="api_chat_page")

]

# শুধু development mode এ media serve করার জন্য
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    