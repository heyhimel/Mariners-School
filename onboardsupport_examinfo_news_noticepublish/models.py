from django.db import models
import uuid
from django_ckeditor_5.fields import CKEditor5Field
from django.core.validators import FileExtensionValidator

# Create your models here.
# onboard support banner
class onboardsupport_hero_banner_info(models.Model):
    banner_title = models.CharField(max_length=120, help_text="Keep it short.This will show at top of the page.")
    banner_description = models.TextField(blank=True, null=True, help_text="1 or 2 line that will attract the user. This will be seen below the banner tittle name.")

    def __str__(self):
        return f"{self.banner_title}(onboard support banner name)"

# onboard support item  
class onboardsupport_support_item_details(models.Model):
    icon = models.CharField(max_length=30,help_text="""copy(only one) any icon from below, and paste it here. example: 
                                    (Education & Study)📚 📖 🏫 🧑‍🏫 🧠 ✏️ 📝 📒 📓 📔 🗒️ 🧮 📐 📏 🧾 🎓 🧑‍🎓 👩‍🎓 🧑‍🏫 💡
                                    (Work & Tools) 💼 🧰 🛠️ ⚙️ 🪚 🔧 🔩 🧱 🧑‍💻 👩‍💻 🗂️ 🧾 📈 📊 📋 🗃️ 🗄️ 📁 📂
                                    (Money & Business) 💰 💸 💵 💴 💶 💷 💳 🪙 💹 📈 📉 🏦 🏛️ 🧾 🧮 🪙 💼 🏧
                                    (Time & Planning) ⏰ ⏱️ ⏲️ 🕐 🕒 🕕 🕘 🕛 📅 📆 🗓️ 🕓 🕔 🕤 🕦 🕧 ⌛ ⏳ 🗒️
                                    (Motivation & Feelings) ❤️ 💪 😍 🤩 🥰 😊 🙌 👏 🙏 🤝 ✨ 🌟 💫 🌈 🎯 🚀 🧭 🔥 💥 🌞 🌻 🌸 💎
                                    (Creativity & Media) 🎨 🎬 🎥 🎧 🎤 🎹 🎼 🎵 🎶 📸 🖼️ 🧑‍🎨 👩‍🎨 🖌️ 🖍️ 🪄 ✨ 🧵 🪡 🧶
                                    (Travel & Nature) ✈️ 🚗 🚕 🚆 🚀 🚢 ⛺ 🏖️ 🌄 🌅 🌆 🌃 🌌 🌊 ⛰️ 🏕️ 🪵 🌿 🌳 🌻 ☀️ 🌧️ 🌈 🌙
                                    (Technology & Coding) 💻 🖥️ 🖱️ ⌨️ 🧠 🧮 📱 🧑‍💻 👩‍💻 🖲️ 💾 📀 🧑‍🔬 ⚙️ 🔒 🧰 🧑‍🔧 🧪 🧬 🤖
                                    (Communication & Social) 💬 💭 🗨️ 🗣️ 📢 📣 📨 📩 📧 📞 ☎️ 📱 📲 💌 💬 👥 🤝 🌐 🧑‍🤝‍🧑 🤗
                                    (Success & Achievement) 🏆 🥇 🥈 🥉 🎖️ 🏅 🎯 🚀 💫 🔥 🏁 🎉 🎊 🪄 🌟 🥳 🙌 💎 🏔️ 🏅
                                    (Energy & Focus) ⚡ 🔥 💥 🌞 🌈 ☀️ 🌟 💪 🎯 🚀 🧭 🕹️ 🔋 ⚙️ ✨ 🧠 ❤️
                                    (General / Decorative) ⭐ 🌟 💫 ✨ 🎀 🎈 🎉 🎊 💐 🌹 🌻 🌸 🍀 🌺 🍎 🍇 ☕ 🍕 🎂 🧁 🎁 🔖 """)
    title = models.CharField(max_length=50,help_text="such as: Report Writing,Trouble Shooting, Training Programs, Career Guidance, Educational Resources, Community Support")
    subtitle = models.CharField(max_length=100,blank=True,null=True,help_text="such as: Professional Documentation, Technical Support, Skill Development, Professional Development, Learning Materials, Peer Networking")
    details_about_this_support_item = CKEditor5Field(help_text="write in details")
    feature_highlight_list = models.TextField(blank=True, null=True, help_text="write line by line. otherwise it won't be highlight.")

    def __str__(self):
        return f"{self.title}(support item)"

YES_NO_CHOICES = [
        ('yes', 'Yes'),
        ('no', 'No'),
    ]
   
# examinfo banner
class examinfo_hero_banner_info(models.Model):
    banner_title = models.CharField(max_length=120, help_text="Keep it short.This will show at top of exam info page.")
    banner_description = models.TextField(blank=True, null=True, help_text="1 or 2 line that will attract the user. This will be seen below the banner tittle name.")

    def __str__(self):
        return f"{self.banner_title}(exam info banner name)"

# exam country
class examinfo_exam_country(models.Model):
    country_name = models.CharField(max_length=50, help_text="write the country name where the exam will be held.example: Bangladesh, India, Kenya, England etc.")
    def __str__(self):
        return f"{self.country_name}"
# exam class name 
class examinfo_class_level(models.Model):
    class_name = models.TextField(help_text="example: Class 1,Class 2, class 3/5 etc..")
    def __str__(self):
        return f"{self.class_name}"
    
DEPARTMENT_CHOICES = [
        ('deck', 'Deck'),
        ('engine', 'Engine'),
    ]
# examinfo exam details
class examinfo_exam_details_basic(models.Model):
    id = models.UUIDField(default=uuid.uuid4, unique=True, primary_key=True)
    exam_title = models.CharField(max_length=100,help_text="example: STCW Basic Safety Training, Class 1 COC (Master/Chief Engineer), Electrical Engineer COC (ETO), etc..")
    exam_class = models.ForeignKey(examinfo_class_level,on_delete=models.CASCADE,related_name="class_record",help_text="choose class for this exam")
    exam_country = models.ForeignKey(examinfo_exam_country,on_delete=models.CASCADE,related_name="country_record",help_text="In which country the exam will held. choose the country for this exam")
    department = models.CharField(max_length=7,choices=DEPARTMENT_CHOICES,help_text="choose department for this exam")
    exam_application_start_date = models.DateTimeField(help_text="select date and time when the aplication for the exam will start")
    exam_application_end_date = models.DateTimeField(help_text="select date and time when the aplication for the exam will close")
    exam_taken_date = models.DateTimeField(help_text="Date and Time of exam")
    exam_fee = models.CharField(max_length=20,help_text="SGD 600,AUD 800,£450,$500 etc")
    exam_center = models.TextField(help_text="write the exact location where the candidate will sit down for exam. like as: Kolkata Port Training Center,Chittagong Maritime Academy,Southampton Maritime Institute, etc..")

    def __str__(self):
        return f"{self.exam_title}(individual exam details)"
    
class examinfo_exam_details_application_form_link(models.Model):
    select_exam = models.OneToOneField(
        examinfo_exam_details_basic,   # related model name
        on_delete=models.CASCADE,
        related_name='exam_application_link',         # later you can access with exam.exam_pdf
        help_text="Select the exam this form link belongs to"
    )
    application_form_or_website_link = models.TextField(help_text="website link of the exam or application form link of the exam")

    def __str__(self):
        return f"exam application link of '{self.select_exam.exam_title}'"
    
class examinfo_exam_details_coc_requirements_eligibility_criteria_others_qualifications(models.Model):
    select_exam = models.OneToOneField(
        examinfo_exam_details_basic,   # related model name
        on_delete=models.CASCADE,
        related_name='coc_requirement',         # later you can access with exam.exam_pdf
        help_text="Select the exam this coc_requirements belongs to"
    )
    designation_role = models.CharField(max_length=100,help_text="example: OICEW,Master Mariner,Chief Mate,Second Engineer,Chief Engineer")
    designation_role_short_description = models.CharField(help_text="example: Officer in Charge of Engineering Watch,Second Engineer,Chief Engineer")
    sea_experience = models.TextField(null=True,blank=True, help_text="write the sea experience line by line.example: 6 month watchkeeping supervision, 12 month structured onboard training.")
    educational_qualification = models.TextField(null=True,blank=True,help_text="write the educational qualification line by line.example: 6 month watchkeeping supervision, 12 month structured onboard training.")
    medical_fitness = models.TextField(null=True,blank=True,help_text="write the medical fitness line by line.example: Medical fitness certificate, Vision test (correctable to 6/6),Color vision assessment,Hearing test requirements")
    exam_readiness_tips = models.TextField(null=True,blank=True,help_text="write line by line.example: Marine Engineering Knowledge , Electrotechnology & Control Engineering, Maintenance & Repair, Controlling Operation of Ship")
    others_qualifications = CKEditor5Field(null=True,blank=True,help_text="write line by line.example: write what you want to display for the people")

    def __str__(self):
        return f"coc requirements,ekigibility,qualifications of exam '{self.select_exam.exam_title}'"

class examinfo_exam_details_application_process(models.Model):    
    select_exam = models.ForeignKey(
        examinfo_exam_details_basic,   # related model name
        on_delete=models.CASCADE,
        related_name='all_application_process',         # later you can access with exam.exam_pdf
        help_text="Select the exam this faq belongs to"
    ) 
    process_title = models.CharField(max_length=150, help_text="example: Verify eligibility, Collection of required documents, Online Application, Payment of feesVerify Document, Admit Card Download")
    small_description_of_process_title = models.TextField(help_text="write 2 or 3 sentence about process title")
    importatnt_information = models.TextField(help_text="write line by line")
    def __str__(self):
        return f"application process of {self.select_exam.exam_title}"

class examinfo_exam_details_important_note_general(models.Model):
    select_exam = models.OneToOneField(
        examinfo_exam_details_basic,   # related model name
        on_delete=models.CASCADE,
        related_name='important_note',         # later you can access with exam.exam_pdf
        help_text="Select the exam this important note belongs to"
    )
    note1_title = models.CharField(max_length=100,null=True,blank=True,help_text="short title")
    note1_description = CKEditor5Field(null=True,blank=True, help_text="share what you want. it will be shown in exam deatils page.")
    note2_title = models.CharField(max_length=100,null=True,blank=True,help_text="short title what of description")
    note2_description = CKEditor5Field(null=True,blank=True, help_text="share what you want. it will be shown in exam deatils page.")
    others = CKEditor5Field(null=True,blank=True, help_text="share what you want. it will be shown in exam deatils page.")

    def __str__(self):
        return f"important note of exam '{self.select_exam.exam_title}'"

class examinfo_exam_details_faq_answer(models.Model):
    select_exam = models.ForeignKey(
        examinfo_exam_details_basic,   # related model name
        on_delete=models.CASCADE,
        related_name='all_faq',         # later you can access with exam.exam_pdf
        help_text="Select the exam this faq belongs to"
    ) 
    question = models.TextField(help_text="write the question that user want to know in general")
    answer = models.TextField(help_text="write the answer of the above question")

    def __str__(self):
        return f"{self.question} of exam '{self.select_exam.exam_title}'"

class examinfo_exam_details_download_documents(models.Model):
    select_exam = models.OneToOneField(
        examinfo_exam_details_basic,   # related model name
        on_delete=models.CASCADE,
        related_name='exam_pdf',         # later you can access with exam.exam_pdf
        help_text="Select the exam this PDF belongs to"
    )
    all_documents_title = models.CharField(max_length=100,help_text="write the all documents name separated by comma what you are going to be added")
    pdf_file_important_note_guideline = models.FileField(
        upload_to='exam_pdf_uploads/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
        help_text="Important notes or guidelines that you want to provide. Only PDF files are allowed.",
        null=True,blank=True
    )
    pdf_file_syllabus = models.FileField(
        upload_to='exam_pdf_uploads/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
        help_text="syllabus of the exam. Only PDF files are allowed.",
        null=True,blank=True
    )
    pdf_file_previous_question_bank = models.FileField(
        upload_to='exam_pdf_uploads/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
        help_text="Question list for this exam. Only PDF files are allowed.",
        null=True,blank=True
    )
    pdf_file_others_document = models.FileField(
        upload_to='exam_pdf_uploads/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
        help_text="Extra Documents for this exam. Only PDF files are allowed.",
        null=True,blank=True
    )

    def __str__(self):
        return f"{self.select_exam.exam_title}'s - PDF"

# news category
class news_category(models.Model):
    category_name = models.CharField(max_length=50,help_text="letter count must be less than 50. keep it short")
    category_description = models.TextField(null= True, blank= True, help_text="1 or 2 sentence about the category")

    def __str__(self):
        return f"{self.category_name}"

# news details
class news_details(models.Model):
    category = models.ForeignKey(news_category,on_delete=models.CASCADE,related_name="news_record")
    id = models.UUIDField(default=uuid.uuid4, unique=True, primary_key=True)
    is_published_for_all = models.CharField(max_length=5,default='yes',choices=YES_NO_CHOICES,help_text="choose whether this news is published or not")
    tag = models.CharField(max_length=50,help_text="Short form of your news. less than 2 words. example: sea safty, rules sea, life jacket,")
    short_title = models.CharField(max_length=100, help_text="keep it short. such as: safety rules law")
    actual_title = models.CharField(max_length=150, help_text="Like as: safety rules law which have to maintain")
    time_to_read = models.CharField(max_length=20, help_text="How many time it will take to read.example: 4 min read")
    news_writer_name = models.CharField(max_length=50,help_text="example: Mariner Satinath Ghosh")
    designation_news_writer = models.CharField(max_length=50,help_text="example: Senior Marine Engineer")
    experience_of_writer = models.TextField(help_text="example: Having experience more than 20 years in marine engineering and education")
    image = models.ImageField(upload_to="news_image/", help_text="maintain raito 3:2. example: 900px by 600px")
    description_of_news = CKEditor5Field(help_text="copy and use icon in news  => ★, ✔, ❌, →, ↑, ✓, ♥, ♻, ✅ ✔ ✓ ✗ ✘ ☑,★ ☆ ✮ ✯ ⛤ ⛥ ⭐ → ← ↑ ↓ ↔ ↕ ↩ ↪ ➡ ↠ ⇢ ➤ ➔ ➜ ☎ 💬 ✉ ✆ ✍ ✏ ⏰ ⏱ ⏲ ⌛ ⏳ ♻ ⚙ ⚡ 🔋 💧 🔥 ♥ ❤ 💕 💖 💘 💓 💔 💗 💙 💚 💛 💜 💰 💵 💶 💷 💴 💸 📅 📆 📰 🗞️ 🗒️ 💡 🔦 💭 💬 💭 🚀 💻 🖥️ 📱 ⚙️ 🧠 📍 📌 📎 📏 📐 ⚠ ⚡ 🔥 🚫 ❗ ❕ ❓ ❔") # <-- এখন এখানে Bold, Header, ইত্যাদি লেখা যাবে
    views_count = models.IntegerField(default=0,help_text="The number of how many people read this news. Don't edit this. When people will visit this page, this value will automatically increase by the system")
    publish_date = models.DateTimeField()

    def __str__(self):
        return f"{self.short_title} under {self.category} category"
    
# news comments
class news_comments_people(models.Model):
    news = models.ForeignKey(news_details,on_delete=models.CASCADE,related_name="comments_record")
    commentator_name = models.TextField(help_text="people who commented")
    commentator_email = models.TextField(help_text="commentator email")
    comment_details = models.TextField()
    publish_this_comment = models.CharField(max_length = 5, default='yes',choices=YES_NO_CHOICES, help_text = "if you choose 'yes' then the comment will open and can see everyone. If choose 'no' it will not publish and not see in the page.")
    comment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.commentator_name} commented on {self.news} at {self.comment_date}"
    
# newsletter subscriber
class newsletter_subscriber(models.Model):
    subscriber_email = models.TextField(help_text="email of the subscriber")
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subscriber_email} subscribed at {self.date}"
    