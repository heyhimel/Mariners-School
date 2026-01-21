# ⚓ Mariners School Web Application

A full-featured **Django-based educational web platform** designed for mariners and maritime students.  
The system is built using **Django native APIs and views (NOT Django REST Framework)** and provides secure authentication, paid content access, exams, blogs, AI chatbot support, and CV generation features.

---

## 🚀 Core Features

### 🔐 Authentication & Account System
- Custom authentication system using **django-allauth**
- Email-based signup & login
- Account verification via email confirmation links
- Fully customized authentication flow (no default templates)

---

### 👥 Role-Based Paid Content System
- Role-based access for **logged-in & paid users**
- Targeted content sharing:
  - 📄 Notes
  - 📘 PDFs
  - 🎥 Videos
  - 📁 Documents
- Content access controlled by user role & subscription
- Files can be:
  - 📥 Downloaded
  - 👁 Viewed using iframe
- Advanced **search & filter system** for all learning resources

---

### 🤖 AI Chatbot (Google Gemini API)
- Simple AI-powered chatbot built using **Google Gemini API**
- Chat responses generated dynamically
- Full chat history stored in the database
- User-wise conversation tracking

---

### 🧩 Django Native API-Based Modules  
*(Built using Django views, forms, models & JSON responses — NOT Django REST Framework)*

#### 📝 Form Handling & Background Tasks
- User input forms collect and validate data
- Data stored securely in the database
- Background tasks handled using **Celery,Redis-based task processing**
- Automatic email notifications sent to admin members via **Gmail**
- Subscription system:
  - Subscribed users receive **daily updated news emails**

---

#### 📰 Blog & News System
- Fully dynamic blog & news management system
- Category-based news filtering
- Popular news section
- View count & comment count tracking
- Comment system for each news item
- News content managed using **CKEditor**
- All operations handled via **Django native API logic**

---

#### 📝 Exam Management System
- Structured exam management module
- Exam categories & filtering system
- Dynamic exam listings
- Designed for academic & certification-based exams
- Backend logic implemented using Django native APIs

---

#### 📄 CV Builder System
- CV generation from user profile data
- Multi-step form-based data collection
- Step-by-step progress saved dynamically
- Template-based professional CV generation
- CV download functionality
- Entire workflow built using Django native APIs

---

### 🗂 Dynamic Content Management (CRUD)
- Media files & page content controlled from the database
- Full **Create, Read, Update, Delete (CRUD)** operations
- Admin-managed dynamic updates for all pages

---

## 🛠 Technology Stack

- **Backend:** Python, Django
- **API Architecture:** Django Native APIs (Views & JSON, NOT DRF)
- **Authentication:** django-allauth
- **Database:** PostgreSQL
- **Background Tasks & Caching:** Redis
- **AI Integration:** Google Gemini API
- **Rich Text Editor:** CKEditor
- **Frontend:** HTML, CSS, JavaScript
- **Email Service:** Gmail SMTP
- **File Handling:** PDF, Video & Document Management

---

## 📂 Project Structure

```text
mariners_school/
│── manage.py
│── README.md
│── requirements.txt
│── accounts/
│── business_coc_contactus_helpcenter_onboard_support/
│── mariners_school/
│── knowledge_center/
│── onboardsupport_examinfo_news_noticepublish/
│── .env
│── templates/
│── static/
│── media/
