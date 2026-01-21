from django.db import models

# Create your models here.
# COC section
class coc_hero_banner_info(models.Model):
    banner_title = models.CharField(max_length=120, help_text="Keep it short.This will show at top of COC page.")
    banner_description = models.TextField(blank=True, null=True, help_text="1 or 2 line that will attract the user. This will be seen below the banner tittle name.")

    def __str__(self):
        return f"{self.banner_title}(coc banner name)"
    
class coc_services_name_details(models.Model):
    name = models.CharField(max_length=100, help_text="Keep it short(max 100 character).This will show in grid box under the section of COC service.")
    description = models.TextField(blank=True, null=True, help_text="1 or 2 line about this service. It will be seen in grid box below the name.")

    def __str__(self):
        return f"{self.name}(coc service name)"
    
class coc_additional_section(models.Model):
    section_name = models.CharField(max_length=100, help_text="write short title.It will make an extra section. And you can add extra information")
    description = models.TextField(blank=True, null=True, help_text="Write more information about the section")
    bullet_point = models.TextField(help_text="write line by line otherwise it will not highlight")
    infographic_image = models.ImageField(help_text="700 by 700 pixel image. try to maintain same ratio.")

    def __str__(self):
        return f"{self.section_name} added as an extra section"

class coc_contacted_people_for_coc_assistance(models.Model):
    name = models.TextField()
    email = models.TextField()
    contact_platform = models.TextField()
    social_media_profile_link = models.TextField(blank=True, null=True)
    mariner_department = models.CharField(max_length=20)    
    subject_of_contact = models.TextField(blank=True, null=True)
    service_asked_for = models.TextField()
    detailed_message_from_user = models.TextField()
    message_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} needs coc({self.mariner_department}) service.({self.message_date})"

# contact us section
class contactus_hero_banner_info(models.Model):
    banner_title = models.CharField(max_length=120, help_text="Keep it short.This will show at top of COC page.")
    banner_description = models.TextField(blank=True, null=True, help_text="1 or 2 line that will attract the user. This will be seen below the banner tittle name.")

    def __str__(self):
        return f"{self.banner_title}(contact us page banner name)"

class contactus_contact_method_and_social_link(models.Model):
    phone_number = models.CharField(max_length=25, help_text="Write phone number with country code. like as +8801521521015. Start with +,No spaces,No dashes,No extra characters")
    email = models.CharField(max_length=50, help_text="Write email or gmail address carefully")
    whatsapp_link = models.TextField(blank=True,null=True,help_text="Provide whatsapp link not whatsapp number.Something like this 'https://wa.me/8801710469559'")
    facebook_link = models.TextField(blank=True,null=True,help_text="Provide mariners school facebook page or profile link")
    linkedin_link = models.TextField(blank=True,null=True,help_text="Provide mariners school linkedin page or profile link")
    telegram_link = models.TextField(blank=True,null=True,help_text="mariners school's Telegram profile link, such as https://t.me/username")
    youtube_link = models.TextField(blank=True,null=True,help_text="mariners school's youtube channel link")
    instagram_link = models.TextField(blank=True,null=True,help_text="mariners school's Instagram profile or link.")
    twitter_link = models.TextField(blank=True,null=True,help_text="mariners school's Twitter profile or page link, such as https://t.me/username")

    def __str__(self):
        return f"All contact Link"

class contactus_office_information(models.Model):
    officer_name = models.CharField(max_length=35,help_text="write like this => 'Satinath Ghosh, Mariner'")
    officer_designation = models.CharField(max_length=35,help_text="write like this => 'Director & Founder' or 'CEO'")
    office_address = models.TextField(blank=True,null=True,help_text="write address line by line.1st part in 1st line, 2nd part in 2nd line.....")
    office_hours = models.TextField(blank=True,null=True,help_text="write about hours line by line.1st part in 1st line, 2nd part in 2nd line.....")
    google_map_location_link = models.TextField(blank=True,null=True,help_text="Go to google map, point the office location. From the share option tap embed map. Now copy the HTML embedded link and provide here.")

    def __str__(self):
        return f"All about Office Information"
    
class contactus_list_of_contacted_people(models.Model):
    full_name = models.TextField()
    social_media_profile_link = models.TextField()
    email_address = models.TextField()
    phone_number = models.TextField(blank=True,null=True)
    subject = models.TextField()
    detailed_message = models.TextField()
    date_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} contacted for {self.subject}"
    
class contactus_faq_and_answer(models.Model):
    question = models.TextField(help_text="write in this way => Do you offer online or in-person classes?")
    answer = models.TextField(help_text="write in this way => We offer both online and in-person training options.......")

    def __str__(self):
        return f"FAQ => {self.question}"
    
# help center section
class help_center_hero_banner_info(models.Model):
    banner_title = models.CharField(max_length=120, help_text="Keep it short.This will show at top of help center page.")
    banner_description = models.TextField(blank=True, null=True, help_text="1 or 2 line that will attract the user. This will be seen below the banner tittle name.")

    def __str__(self):
        return f"{self.banner_title}(Help center banner name)"

class help_center_list_of_contacted_people(models.Model):
    full_name = models.TextField()
    rank = models.TextField()
    age = models.IntegerField()
    have_account = models.CharField(max_length=10)
    email_address = models.TextField()
    phone_number = models.TextField(blank=True,null=True)
    detailed_message = models.TextField()
    date_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} contacted in Help Center"
    
# business page section
class business_hero_banner_info(models.Model):
    banner_title = models.CharField(max_length=120, help_text="Keep it short.This will show at top of COC page.")
    banner_description = models.TextField(blank=True, null=True, help_text="1 or 2 line that will attract the user. This will be seen below the banner tittle name.")

    def __str__(self):
        return f"{self.banner_title}(business page banner name)"
    
class business_list_of_contacted_people(models.Model):
    business_type = models.CharField(max_length=15,null=True,blank=True)
    company_or_institue_name = models.TextField()
    company_or_institue_location = models.TextField()
    phone_number = models.TextField()
    email_address = models.TextField()
    page_or_website_link = models.TextField(null=True,blank=True)
    detailed_message = models.TextField()
    date_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company_or_institue_name} contacted for {self.business_type} service"

class business_expert_team_member(models.Model):
    name = models.CharField(max_length=100, help_text="example => 'captain Satinath'")
    designation = models.CharField(max_length=100,help_text="example: Chief Marine Consultant")
    position_type_display = models.CharField(max_length=100,null=True,blank=True,help_text="example: Technical Lead")
    experience_years = models.CharField(max_length=100,help_text="example: 25+ years")
    primary_credential = models.CharField(max_length=100,null=True,blank=True,help_text="example: Technical Lead")
    additional_credential = models.CharField(max_length=100,null=True,blank=True,help_text="example: 20 industrial project")
    bio = models.TextField(help_text="example: Former ship captain with extensive experience in vessel operations, safety management, and crew training. Specializes in regulatory compliance and operational excellence.")
    expertise_1 = models.CharField(max_length=50,null=True,blank=True,help_text="example: Engineering")
    expertise_2 = models.CharField(max_length=50,null=True,blank=True,help_text="example: Maintenance")
    expertise_3 = models.CharField(max_length=50,null=True,blank=True,help_text="example: Technical Writing")
    linkedin_url = models.TextField(null=True,blank=True,help_text="example: https//:linkedin.in/satinath")
    photo = models.ImageField(help_text="ensure same ratio (300x300 or 500x500) pixels image to better preview")
    
    def __str__(self):
        return f"{self.name}(business_expert_team_member)"
    
class business_teams_certification_and_accreditations(models.Model):
    certification_icon = models.CharField(max_length=100,help_text="""copy(only one) any icon from below, and paste it here. example: 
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
    certification_details = models.TextField(help_text="example: STCW Certified Instructors, ISM/ISPS Code Auditors, Master Mariners & Chief Engineers, Advanced Degrees in Maritime Studies. ")

    def __str__(self):
        return f"certification => {self.certification_details}"
    
class business_why_choose_our_team(models.Model):
    icon = models.CharField(max_length=100,help_text="""copy(only one) any icon from below, and paste it here. example: 
🚢 Ship / জাহাজ  ⚓ Anchor / নোঙর  🛳️ Cruise Ship / যাত্রীবাহী জাহাজ  ⛴️ Ferry / ফেরি  🛥️ Yacht / ব্যক্তিগত জাহাজ  🚤 Speedboat / স্পিড বোট  🧭 Compass / দিক নির্দেশনা  🗺️ Map / রুট ম্যাপ  
🌊 Wave / সমুদ্র  🌅 Sunrise / সূর্যোদয়  🌇 Sunset / সূর্যাস্ত  🌤️ Clear Sky / পরিষ্কার আকাশ  🌧️ Rain / বৃষ্টি  ⛈️ Storm / ঝড়  💨 Wind / বাতাস  🌪️ Cyclone / ঘূর্ণিঝড়  
🧑‍✈️ Captain / অফিসার  👨‍✈️ Chief Engineer / নেভিগেশন অফিসার  👩‍✈️ Female Officer / মহিলা অফিসার  🧑‍🔧 Crew / মেকানিক  🎓 Training / প্রশিক্ষণ
🧳 Travel / সাইন অন / সাইন অফ  🧍‍♂️🧍‍♀️ Crew Members / টিম  
⚙️ Machinery / ইঞ্জিন রুম  🔧 Maintenance / মেরামত  🧯 Safety Equipment / নিরাপত্তা সরঞ্জাম  🔭 Telescope / নজরদারি  🧰 Tools / টুলস  📟 Radio / যোগাযোগ যন্ত্র  💻 Log / অনলাইন ড্যাশবোর্ড  
📡 Satellite / সিগন্যাল  🌐 Internet / গ্লোবাল কানেকশন  📞 Contact / যোগাযোগ  💬 Chat / বার্তা  📨 Mail / মেইল  🤝 Support / সহায়তা  
📄 Document / নথি  🧾 Contract / চুক্তি 📅 Schedule / সময়সূচি  💼 Career / চাকরি  🎯 Goal / লক্ষ্য  🚀 Career Growth / উন্নতি  
❤️ Love / ভালোবাসা  🎵 Music / বিনোদন  🕊️ Peace / শান্তি  🧘 Relax / বিশ্রাম  🌏 Global / বিশ্বব্যাপী  🛒 Shop / দোকান  
""")
    title = models.TextField(help_text="such as: Real Sea Experience,Technical Mastery..")
    explain_reason = models.TextField(help_text="example: Every team member has extensive hands-on experience working aboard vessels, understanding the real challenges you face. 🌍⚡🔧🤝🌊📚🎓🔍💼")

    def __str__(self):
        return f"reason => {self.title}"

class business_service_item(models.Model):
    service_title_icon = models.CharField(max_length=100,help_text="""copy(only one) any icon from below, and paste it here. example: 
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
    service_title = models.CharField(max_length=100,help_text="example: 'For Institute' or 'For Company', or For Enterprize")
    service_target = models.CharField(max_length=100,help_text="example: Educational Support or Corporate Solutions ")
    service_description = models.TextField(help_text="example: Mariner's School helps your business make useful training materials for your crew onboard...")
    service_highlight_icon = models.TextField(help_text="""write each icon line by line. copy any icon from 'service_title_icon' field above, and paste it here. number of highlight_icon = number of service_highlight.""")
    service_highlight = models.TextField(help_text="Write line by line. otherwise it won't be highlight. number of highlight_icon = number of service_highlight. ")

    def __str__(self):
        return f"service => {self.service_title}"
    