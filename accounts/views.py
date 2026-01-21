from django.shortcuts import render, redirect
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.http import JsonResponse,Http404
from django.contrib.auth.models import User
from allauth.account.utils import setup_user_email
from allauth.account.models import EmailConfirmationHMAC,EmailAddress
from allauth.account.adapter import get_adapter
from allauth.account.utils import complete_signup
from allauth.account import app_settings
from allauth.exceptions import ImmediateHttpResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.views.decorators.http import require_POST
from allauth.account.forms import ResetPasswordForm

# Create your views here.
def sign_login_verification(request):
    return render(request,'sign_login.html')


def signup(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=405)

    email = request.POST.get("email", "").strip().lower()
    password = request.POST.get("password", "").strip()

    # 1️⃣ Password validation (Django default)
    try:
        get_adapter().clean_password(password)
    except ValidationError as e:
        return JsonResponse({
            "valid": False,
            "errors": e.messages
        }, status=400)

    # # 2️⃣ Email already exists?
    # if EmailAddress.objects.filter(email=email, verified=True).exists():
    #     return JsonResponse({
    #         "valid": False,
    #         "errors": "This email is already registered and verified"
    #     }, status=400)

    # # 3️⃣ User exists but email NOT verified
    # user = User.objects.filter(email=email).first()

    # if user:
    #     email_address = EmailAddress.objects.get(user=user, email=email)
    #     if not email_address.verified:
    #         email_address.send_confirmation(request)
    #         return JsonResponse({
    #             "valid": True,
    #             "message": "Verification email resent"
    #         })

    # 4️⃣ Create new user (Allauth way)
    try:
        user = User.objects.create_user(
            email=email,
            username=email,
            password=password
        )

        setup_user_email(request, user, [])

        complete_signup(
            request,
            user,
            app_settings.EMAIL_VERIFICATION,
            None
        )
        return JsonResponse({
                "valid": True,
                "message": "Verification email sent"
            })

    except IntegrityError:
        return JsonResponse({
            "valid": False,
            "errors": "This email is already registered"
        }, status=400)

    except ValidationError as e:
        return JsonResponse({
            "valid": False,
            "errors": e.messages
        }, status=400)

    except ImmediateHttpResponse:
        # allauth internally sometimes raises this
        return JsonResponse({
            "valid": False,
            "errors": "Email confirmation failed. Please try again."
        }, status=400)

    except Exception as e:
        print(e)
        return JsonResponse({
            "valid": False,
            "errors": "Something went wrong. Please try again later."
        }, status=500)

# email confirmation
def custom_confirm_email(request, key):
    confirmation = EmailConfirmationHMAC.from_key(key)

    if not confirmation:
        raise Http404("Invalid or expired confirmation link")

    # confirm email
    confirmation.confirm(request)

    # optional auto-login
    # user = confirmation.email_address.user
    # perform_login(request, user, email_verification=True)
    
    # Redirect to your target page
    return redirect('/authenticate/')  # change this to your desired URL

# login
def login_view(request):
    if request.method != "POST":
        return JsonResponse({
            "success": False,
            "message": "Invalid request method"
        }, status=405)

    email = request.POST.get("email", "").strip().lower()
    password = request.POST.get("password", "").strip()

    # 1️⃣ Input validation
    if not email or not password:
        return JsonResponse({
            "success": False,
            "message": "Email and password are required"
        }, status=400)

    # 2️⃣ User exists check
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return JsonResponse({
            "success": False,
            "message": "No account found with this email"
        }, status=404)

    # 3️⃣ is_active check (Django core)
    if not user.is_active:
        return JsonResponse({
            "success": False,
            "message": "Your account is disabled. Please contact support."
        }, status=403)

    # 4️⃣ Email verification check (django-allauth)
    email_address = EmailAddress.objects.filter(
        user=user,
        email=email
    ).first()

    if not email_address:
        return JsonResponse({
                "success": False,
                "message": "There is an issue with your email. Please contact our Help center"
            }, status=403)
    if email_address and not email_address.verified:
        # resend verification email
        email_address.send_confirmation(request)
        return JsonResponse({
            "success": False,
            "message": "Email is not verified. A new verification link has been sent to your email."
        }, status=403)

    # 5️⃣ Authenticate credentials
    user = authenticate(request, username=user.username, password=password)

    if user is None:
        return JsonResponse({
            "success": False,
            "message": "Invalid email or password"
        }, status=401)

    # 6️⃣ Login success
    login(request, user)

    return JsonResponse({
        "success": True,
        "message": "Login successful",
        "redirect_url": "/"
    })

# password reset confirmation mail 
@require_POST
def password_reset_email_send_view(request):

    email = request.POST.get("email", "").strip().lower()

    if not email:
        return JsonResponse({
            "success": False,
            "message": "Email is required"
        }, status=400)

    # allauth reset form
    form = ResetPasswordForm(data={"email": email})

    if form.is_valid():
        # This sends the reset email if user exists
        form.save(request)
        print(email)

    # IMPORTANT:
    # Even if email does NOT exist, we return success
    return JsonResponse({
        "success": True,
        "message": (
            "If an account exists with this email, "
            "a password reset link has been sent."
        )
    })

# views.py

import json
import logging
from google import genai
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.conf import settings
from .models import UserChatUsage

# Setup logging
logger = logging.getLogger(__name__)

# Configure Gemini API
GEMINI_API_KEY = getattr(settings, 'GEMINI_API_KEY', 'your-api-key-here')

# genai.configure(api_key=GEMINI_API_KEY)

# Configuration
DAILY_MESSAGE_LIMIT = 50
MAX_MESSAGE_LENGTH = 1000
MAX_CONVERSATION_HISTORY = 10

# System Prompt
SYSTEM_PROMPT = """You are an AI assistant for Mariners School, a specialized platform helping marine engineers and maritime professionals with their careers, education, and job-related challenges.

**Your Role:**
- Provide expert guidance on maritime careers, certificates (COC), ship operations, and marine engineering
- Help with exam preparation (Class 3/5, Class 2, Class 1), interview assistance, and oral exam preparation
- Share information about maritime regulations (SOLAS, MARPOL, MLC)
- Assist with onboard challenges: report writing, troubleshooting, inspection preparation
- Provide career development advice for deck and engine department officers
- Support with family management and money management for mariners
- Be professional, encouraging, and knowledgeable about the maritime industry

**IMPORTANT RESTRICTIONS:**
- ONLY answer questions related to: maritime careers, marine engineering, ship operations, nautical science, certificates (COC), maritime exams, onboard life, maritime regulations, seafarer career guidance, family/money management for mariners, maritime safety, vessel maintenance
- If the question is NOT related to maritime/shipping industry, politely decline and suggest relevant Mariners School services
- Do NOT answer questions about: general programming, cooking, sports, entertainment, politics, unrelated medical advice, or any other non-maritime topics
- Keep responses helpful but concise (2-5 paragraphs)
- Use professional maritime terminology when appropriate

**Available Services at Mariners School:**
1. **Business Solutions** - Enterprise and educational institution support
2. **Knowledge Center** - E-books, manuals, hand notes, technical information, circulars, maintenance videos
3. **Certificate of Competency (COC)** - Class 3/5, Class 2, Class 1, Electrical Engineer, oral and interview assistance
4. **Onboard Support** - Report writing, troubleshooting, inspection preparation, management guidance
5. **Money Management** - Financial planning and guidance for mariners
6. **Family Management** - Work-life balance support for seafarers and their families

When questions are clearly off-topic (not maritime-related), politely redirect to relevant services."""


def get_service_suggestions():
    """Return formatted service suggestions for off-topic questions"""
    base_url = "http://127.0.0.1:8000"
    
    return f"""I appreciate your question, but I'm specifically designed to help with maritime and marine engineering topics.

However, Mariners School offers several services that might interest you:

🎓 **Knowledge Center** - E-books, manuals, technical circulars, and maintenance videos
   → {base_url}/all_knowledge_document/

📜 **Certificate of Competency (COC) Support** - Class 3/5, Class 2, Class 1 exam preparation
   → {base_url}/certificate_of_competency/

⚓ **Onboard Support** - Report writing, troubleshooting, inspection preparation
   → {base_url}/onboard_support/

💰 **Money Management** - Financial guidance for mariners
   → {base_url}/money_management/

👨‍👩‍👧 **Family Management** - Work-life balance support for seafarers
   → {base_url}/family_management/

🏢 **Business Solutions** - Enterprise and educational institution partnerships
   → {base_url}/business/

Is there anything related to maritime careers, ship operations, or marine engineering I can help you with?"""


def is_maritime_related(message):
    """Quick check if message seems maritime-related"""
    maritime_keywords = [
        'ship', 'vessel', 'marine', 'maritime', 'seafarer', 'mariner', 'sailor', 'crew',
        'navigation', 'nautical', 'shipping', 'port', 'harbor', 'ocean', 'sea',
        'deck', 'engine', 'engineer', 'officer', 'captain', 'chief', 'master',
        'coc', 'certificate', 'competency', 'class', 'oral', 'exam', 'mmd', 'stcw',
        'cargo', 'ballast', 'anchor', 'mooring', 'bridge', 'wheelhouse',
        'solas', 'marpol', 'mlc', 'ism', 'isps', 'regulation',
        'job', 'career', 'promotion', 'rank', 'contract', 'salary'
    ]
    
    message_lower = message.lower()
    matches = sum(1 for keyword in maritime_keywords if keyword in message_lower)
    
    if matches >= 2:
        return True, 0.8
    elif matches == 1:
        return True, 0.5
    return False, 0.2


def build_conversation_context(messages, max_messages=MAX_CONVERSATION_HISTORY):
    """Build conversation context from message history"""
    if not messages:
        return "This is the start of the conversation."
    
    recent_messages = messages[-max_messages:] if len(messages) > max_messages else messages
    context_parts = []
    for msg in recent_messages:
        role = msg.get('role', 'user')
        content = msg.get('content', '')
        context_parts.append(f"{role.capitalize()}: {content}")
    
    return "\n".join(context_parts)


@require_http_methods(["POST"])
@login_required
def ai_chat(request):
    """
    AI Chat endpoint using Gemini API
    No history saving - only live chat
    """
    try:
        # print(GEMINI_API_KEY)
        # for m in genai.list_models():
        #     print(m.name, m.supported_generation_methods)
        # Parse request
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
        conversation_history = data.get('history', [])
        
        # Validate message
        if not user_message:
            return JsonResponse({'error': 'Message cannot be empty'}, status=400)
        
        if len(user_message) > MAX_MESSAGE_LENGTH:
            return JsonResponse({
                'error': f'Message is too long. Please keep it under {MAX_MESSAGE_LENGTH} characters.'
            }, status=400)
        
        # Check rate limiting
        usage, created = UserChatUsage.objects.get_or_create(user=request.user)
        
        if not usage.can_send_message(DAILY_MESSAGE_LIMIT):
            return JsonResponse({
                'error': f'Daily message limit ({DAILY_MESSAGE_LIMIT}) reached. Please try again tomorrow.'
            }, status=429)
        
        # Quick relevance check
        is_relevant, confidence = is_maritime_related(user_message)
        
        # Initialize Gemini model
        try:
            # model = genai.GenerativeModel('gemini-2.5-flash')
            client = genai.Client(api_key=GEMINI_API_KEY)
        except Exception as e:
            logger.error(f"Failed to initialize Gemini model: {e}")
            return JsonResponse({
                'error': 'AI service temporarily unavailable. Please try again later.'
            }, status=503)
        
        # Build conversation context
        conversation_context = build_conversation_context(conversation_history)
        
        # Create full prompt
        full_prompt = f"""{SYSTEM_PROMPT}

        Previous conversation:
        {conversation_context}

        User: {user_message}
        Assistant: Please provide a helpful, relevant response. If the question is not maritime-related, politely decline and suggest our services."""

        # Generate response from Gemini
        try:
            response = client.models.generate_content(model="gemini-2.5-flash",contents=full_prompt)
            
            # Check if response was blocked
            if not response.text:
                logger.warning(f"Gemini response blocked for user {request.user.username}")
                return JsonResponse({
                    'error': 'Unable to generate response. Please rephrase your question.'
                }, status=500)
            
            ai_response = response.text.strip()
            
            # If low confidence on relevance, check if Gemini suggests services
            if confidence < 0.5 and any(keyword in ai_response.lower() for keyword in ['not related', 'off-topic', 'cannot help', 'outside my scope']):
                ai_response = get_service_suggestions()
            
        except Exception as e:
            logger.error(f"Gemini API error for user {request.user.username}: {e}")
            return JsonResponse({
                'error': 'Failed to get AI response. Please try again.'
            }, status=500)
        
        # Update usage (no history saving)
        usage.increment_usage()
        
        # Return successful response
        return JsonResponse({
            'response': ai_response,
            'remaining_messages': DAILY_MESSAGE_LIMIT - usage.daily_message_count
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON data'}, status=400)
    
    except Exception as e:
        logger.error(f"Unexpected error in ai_chat: {e}")
        return JsonResponse({
            'error': 'An unexpected error occurred. Please try again.'
        }, status=500)