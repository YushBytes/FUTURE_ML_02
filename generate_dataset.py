"""
generate_dataset.py
-------------------
Generates a realistic synthetic customer support ticket dataset
and saves it as 'support_tickets.csv' in the current directory.
Run this once before opening the Jupyter Notebook.
"""

import random
import csv

random.seed(42)

# ─── Templates ────────────────────────────────────────────────────────────────

BILLING_TEMPLATES = [
    "I was charged twice for my subscription this month. Please refund the duplicate charge.",
    "My invoice shows an incorrect amount. I should have been billed {amount} but was charged {wrong}.",
    "I cancelled my plan but still got billed. This is unacceptable.",
    "Can you explain the unexpected charge of ${amount} on my account?",
    "My payment method was declined but the money was still deducted from my account.",
    "I need a copy of my last 3 invoices for accounting purposes.",
    "The promotional discount of 20% was not applied to my bill.",
    "I upgraded my plan mid-cycle — why was I charged the full amount?",
    "There's a foreign transaction fee on my bill that shouldn't be there.",
    "I'm being charged for a service I never signed up for. Please investigate.",
    "My annual subscription auto-renewed without notice. I want a refund.",
    "The billing address on my account is wrong and causing payment failures.",
    "I need to update my credit card details to avoid service interruption.",
    "Why was I charged a late fee? I paid on time.",
    "My coupon code didn't work at checkout. I should have gotten 15% off.",
]

TECHNICAL_TEMPLATES = [
    "The application crashes every time I try to upload a file larger than 10MB.",
    "I can't log into my account. The password reset email never arrives.",
    "The dashboard is not loading properly — it's stuck on a blank screen.",
    "API calls are returning 500 errors intermittently since yesterday.",
    "My data export is failing with the error: 'Timeout exceeded'.",
    "The mobile app freezes on the home screen after the latest update.",
    "Notifications are not being sent to my email even though they're enabled.",
    "I'm getting a 'SSL certificate error' when connecting to your service.",
    "The integration with Slack stopped working after I reinstalled the app.",
    "Performance is extremely slow — pages take over 30 seconds to load.",
    "Two-factor authentication is not working. The code is always invalid.",
    "I cannot delete my project. The delete button does nothing when I click it.",
    "The report generation feature throws an error: 'NullPointerException'.",
    "Data sync between my devices stopped working 3 days ago.",
    "The search functionality returns no results even for exact matches.",
    "My account shows 0 storage used but I've uploaded hundreds of files.",
    "The webhook I configured is not receiving any events.",
    "Video uploads are stuck at 0% and never complete.",
]

ACCOUNT_TEMPLATES = [
    "I need to change the email address associated with my account.",
    "Please help me transfer my account to a different owner.",
    "I want to delete my account and all associated data permanently.",
    "My account has been suspended without any explanation. Please review.",
    "I need to merge two accounts — one personal and one business.",
    "Can you reset my two-factor authentication? I lost my phone.",
    "I want to upgrade my plan from Basic to Professional.",
    "How do I add a team member to my account?",
    "I need to change my username. Is that possible?",
    "My account was hacked — please help me secure it immediately.",
    "I'm locked out of my account after too many failed login attempts.",
    "Can I downgrade my subscription without losing my data?",
    "I need to add multiple payment methods to my account.",
    "Please provide all the data stored about me under GDPR request.",
    "I need to set up SSO (Single Sign-On) for my organization account.",
]

GENERAL_TEMPLATES = [
    "How do I export my data in CSV format?",
    "What are the differences between the Basic and Pro plans?",
    "Is there a free trial available for the Enterprise plan?",
    "Can I use your service in multiple countries simultaneously?",
    "How do I contact a human support agent?",
    "What is your data retention policy?",
    "Do you offer any student or non-profit discounts?",
    "How many team members can I add on the Business plan?",
    "Does your platform support dark mode?",
    "Can I integrate your service with Zapier?",
    "What programming languages does your API support?",
    "Is there an offline mode available?",
    "How long does it take to process a refund?",
    "Do you have a mobile app for Android?",
    "What are your customer support hours?",
    "Can I schedule automated reports to be sent weekly?",
]

# ─── Priority Rules ────────────────────────────────────────────────────────────

CATEGORY_PRIORITY_WEIGHTS = {
    "Billing":          {"High": 0.40, "Medium": 0.45, "Low": 0.15},
    "Technical Issue":  {"High": 0.55, "Medium": 0.35, "Low": 0.10},
    "Account":          {"High": 0.35, "Medium": 0.40, "Low": 0.25},
    "General Query":    {"High": 0.10, "Medium": 0.30, "Low": 0.60},
}

URGENT_KEYWORDS = ["hacked", "suspend", "crash", "urgent", "immediately", "twice charged",
                   "locked out", "not working", "500 error", "data loss"]

def assign_priority(text, category):
    weights = CATEGORY_PRIORITY_WEIGHTS[category]
    text_lower = text.lower()
    # Boost to High if urgent keywords present
    if any(kw in text_lower for kw in URGENT_KEYWORDS):
        return random.choices(["High", "Medium"], weights=[0.80, 0.20])[0]
    return random.choices(
        list(weights.keys()),
        weights=list(weights.values())
    )[0]

# ─── Build Dataset ─────────────────────────────────────────────────────────────

CATEGORY_MAP = {
    "Billing":         BILLING_TEMPLATES,
    "Technical Issue": TECHNICAL_TEMPLATES,
    "Account":         ACCOUNT_TEMPLATES,
    "General Query":   GENERAL_TEMPLATES,
}

AMOUNTS   = [9, 19, 29, 49, 99, 149, 199, 299]
WRONG_AMT = [18, 38, 58, 98, 198, 298]

def fill_template(text):
    amt   = random.choice(AMOUNTS)
    wrong = random.choice(WRONG_AMT)
    return text.replace("{amount}", str(amt)).replace("{wrong}", str(wrong))

def generate_dataset(n=1200):
    rows = []
    ticket_id = 1001
    categories = list(CATEGORY_MAP.keys())
    # Distribute roughly equally
    per_cat = n // len(categories)

    for cat in categories:
        templates = CATEGORY_MAP[cat]
        for _ in range(per_cat):
            template = random.choice(templates)
            text     = fill_template(template)
            priority = assign_priority(text, cat)
            rows.append({
                "ticket_id": f"TKT-{ticket_id:04d}",
                "text":      text,
                "category":  cat,
                "priority":  priority,
            })
            ticket_id += 1

    random.shuffle(rows)
    return rows

if __name__ == "__main__":
    data = generate_dataset(1200)
    fieldnames = ["ticket_id", "text", "category", "priority"]
    with open("support_tickets.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"[OK] Generated {len(data)} tickets -> support_tickets.csv")
