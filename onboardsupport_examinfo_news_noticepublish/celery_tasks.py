from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail
from onboardsupport_examinfo_news_noticepublish.models import news_comments_people, newsletter_subscriber

#gmail notification sending task for comments people
@shared_task(bind=True)
def send_gmail_comments(self,obj_id):
    try:
        target_client = news_comments_people.objects.get(id=obj_id)
        message_admin = f"""Details about commentator from news page:
Name of Commentator: {target_client.commentator_name}
Email: {target_client.commentator_email}
Detailed Message: {target_client.comment_details}
Commented at: {target_client.comment_date}

*******Background Database Information for this Commentator******
Database App Name: 'Onboardsupport_examinfo_news_noticepublish'
Databse Table Name: 'news_comments_people'
Record Id: {obj_id}
            """
        # mail send section
        send_mail(
            subject = f"{target_client.commentator_name} commented on {target_client.news.short_title}",
            message = message_admin,
            from_email = settings.EMAIL_HOST_USER, # From email address
            recipient_list = ["satinathbappa@gmail.com"], # "satinathbappa@gmail.com" Your email address (where you want to receive the message)
            fail_silently = False,
        )

        return {"status": "success"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    

#gmail notification sending task for newsletter
@shared_task(bind=True)
def send_gmail_newsletter(self,obj_id):
    try:
        target_client = newsletter_subscriber.objects.get(id=obj_id)
        message_admin = f"""Below person subscribed from news page for newsletter:
Subscriber Email: {target_client.subscriber_email}
Subscribed at: {target_client.date}

*******Background Database Information for this Commentator******
Database App Name: 'Onboardsupport_examinfo_news_noticepublish'
Databse Table Name: 'newsletter_subscriber'
Record Id: {obj_id}
            """
        # mail send section
        send_mail(
            subject = f"1 person recently subscribed",
            message = message_admin,
            from_email = settings.EMAIL_HOST_USER, # From email address
            recipient_list = ["satinathbappa@gmail.com"], # "satinathbappa@gmail.com" Your email address (where you want to receive the message)
            fail_silently = False,
        )

        return {"status": "success"}
    except Exception as e:
        return {"status": "error", "message": str(e)}