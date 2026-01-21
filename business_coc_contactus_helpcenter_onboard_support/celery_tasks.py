from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from business_coc_contactus_helpcenter_onboard_support.models import coc_contacted_people_for_coc_assistance, contactus_list_of_contacted_people, help_center_list_of_contacted_people, business_list_of_contacted_people
# gmail sending task for coc
@shared_task(bind=True)
def send_gmail(self,obj_id):
    try:
        target_client = coc_contacted_people_for_coc_assistance.objects.get(id=obj_id)
        message_admin = f"""Details about service seeker from coc page:
Name: {target_client.name}
Email: {target_client.email}
Prefrred Contact Platform: {target_client.contact_platform}
Social Media Link: {target_client.social_media_profile_link}
Mariner Department: {target_client.mariner_department}
Subject of Inquiry: {target_client.subject_of_contact}
Specific COC Services Included: {target_client.service_asked_for}
Detailed Message: {target_client.detailed_message_from_user}
Time of Contact: {target_client.message_date}

*******Background Database Information for this Person's Data******
Database App Name: 'business_coc_contactus_helpcenter_onboard_support'
Databse Table Name: 'contacted_people_for_coc_assistance'
Record Id: {obj_id}
            """
        # mail send section
        send_mail(
            subject = f"{target_client.name} needs COC services",
            message = message_admin,
            from_email = settings.EMAIL_HOST_USER, # From email address
            recipient_list = ["email2ktah@gmail.com"], # "satinathbappa@gmail.com" (where you want to receive the message)
            fail_silently = False,
        )

        return {"status": "success"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

#gmail notification sending task for contactus
@shared_task(bind=True)
def send_gmail_contactus(self,obj_id):
    try:
        target_client = contactus_list_of_contacted_people.objects.get(id=obj_id)
        message_admin = f"""Details about service seeker from contact_us page:
Name: {target_client.full_name}
Email: {target_client.email_address}
Phone: {target_client.phone_number}
Social Media Link: {target_client.social_media_profile_link}
Subject of Inquiry: {target_client.subject}
Detailed Message: {target_client.detailed_message}
Time of Contact: {target_client.date_time}

*******Background Database Information for this Person's Data******
Database App Name: 'business_coc_contactus_helpcenter_onboard_support'
Databse Table Name: 'contactus_list_of_contacted_people'
Record Id: {obj_id}
            """
        # mail send section
        send_mail(
            subject = f"{target_client.full_name} contacted through Contact Us form",
            message = message_admin,
            from_email = settings.EMAIL_HOST_USER, # From email address
            recipient_list = ["email2ktah@gmail.com"], # "satinathbappa@gmail.com" Your email address (where you want to receive the message)
            fail_silently = False,
        )

        return {"status": "success"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    

#gmail notification sending task for helpcenter
@shared_task(bind=True)
def send_gmail_helpcenter(self,obj_id):
    try:
        target_client = help_center_list_of_contacted_people.objects.get(id=obj_id)
        message_admin = f"""Details about service seeker from business page:
Name: {target_client.full_name}
Rank: {target_client.rank}
Age: {target_client.age}
have account on our site: {target_client.have_account}
Email: {target_client.email_address}
Phone: {target_client.phone_number}
Detailed Message: {target_client.detailed_message}
Time of Contact: {target_client.date_time}

*******Background Database Information for this Person's Data******
Database App Name: 'business_coc_contactus_helpcenter_onboard_support'
Databse Table Name: 'help_center_list_of_contacted_people'
Record Id: {obj_id}
            """
        # mail send section
        send_mail(
            subject = f"{target_client.full_name} contacted through help center form",
            message = message_admin,
            from_email = settings.EMAIL_HOST_USER, # From email address
            recipient_list = ["email2ktah@gmail.com"], # "satinathbappa@gmail.com" Your email address (where you want to receive the message)
            fail_silently = False,
        )

        return {"status": "success"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    
#gmail notification sending task for business
@shared_task(bind=True)
def send_gmail_business(self,obj_id):
    try:
        target_client = business_list_of_contacted_people.objects.get(id=obj_id)
        message_admin = f"""Details about service seeker from help center page:
Type of Business: {target_client.business_type}
Name of Company or Institute: {target_client.company_or_institue_name}
Location: {target_client.company_or_institue_location}
Email: {target_client.email_address}
Phone: {target_client.phone_number}
Detailed Message: {target_client.detailed_message}
Time of Contact: {target_client.date_time}

*******Background Database Information for this Person's Data******
Database App Name: 'business_coc_contactus_helpcenter_onboard_support'
Databse Table Name: 'business_list_of_contacted_people'
Record Id: {obj_id}
            """
        # mail send section
        send_mail(
            subject = f"{target_client.company_or_institue_name} contacted through business page form",
            message = message_admin,
            from_email = settings.EMAIL_HOST_USER, # From email address
            recipient_list = ["satinathbappa@gmail.com"], # "satinathbappa@gmail.com" Your email address (where you want to receive the message)
            fail_silently = False,
        )

        return {"status": "success"}
    except Exception as e:
        return {"status": "error", "message": str(e)}