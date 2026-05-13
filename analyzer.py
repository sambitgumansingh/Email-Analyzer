import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

def analyze_emails(email_list):
    email_text = ""
    for i, email in enumerate(email_list):
        email_text += f"{i+1}. From: {email.get('from', 'Unknown')} | Subject: {email.get('subject', 'No Subject')}\n"

        prompt = f"""
You are an intelligent Email Prioritization Assistant.

Analyze the provided emails and return ONLY the important emails that require attention, action, reply, verification, payment, meeting attendance, deadlines, or contain critical updates.

Mark an email as IMPORTANT if it includes:
- Job opportunities or interview messages
- College/university notices
- OTPs, security alerts, password resets
- Payment confirmations or failed payments
- Project/client updates
- Deadlines, schedules, meetings, events
- Internship or recruitment emails
- Important personal messages
- Urgent support/service notifications
- Emails from starred/frequent contacts
- Emails containing words like:
  "urgent", "important", "action required", "deadline", "verify", "meeting", "interview", "payment", "alert"

Ignore:
- Promotional emails
- Ads and newsletters
- Social media notifications
- Shopping offers
- Spam or marketing content
- Random subscriptions


For every important email return:
1. Sender
2. Subject
3. Date
4. Importance Score (1-10)
5. Short 1-line summary
6. Recommended Action

Show me ONLY the top 5-10 most important emails.

Emails:
{email_text}
"""
    response = model.generate_content(prompt)
    return response.text