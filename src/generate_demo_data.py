"""Create a small, deterministic, explicitly synthetic starter dataset."""
import pandas as pd
from .config import DATA_PATH

EXAMPLES = {
    "Billing": [
        ("My card was charged twice for order", "High"), ("I need a refund for my payment", "Medium"),
        ("The invoice has an incorrect amount", "Medium"), ("I cannot update my billing address", "Low"),
        ("Please explain this subscription charge", "Low"), ("Payment failed but money left my bank", "High"),
        ("Cancel the duplicate transaction immediately", "High"), ("I was billed after cancelling my plan", "High"),
        ("Where can I download my receipt", "Low"), ("My promo code was not applied at checkout", "Medium"),
        ("The tax on my invoice looks wrong", "Medium"), ("Please change the card on my account", "Low"),
        ("I have not received my refund yet", "Medium"), ("There is an unexpected renewal payment", "High"),
        ("Can I get a refund for the annual plan", "Medium"), ("My bank rejected the payment", "Medium"),
        ("The charge on my statement is unfamiliar", "High"), ("I need help understanding my invoice", "Low"),
        ("I was charged twice and need help urgently", "High"), ("Please send a corrected billing receipt", "Low"),
    ],
    "Technical": [
        ("The application crashes when I open settings", "High"), ("I cannot upload a file to the website", "Medium"),
        ("The dashboard is loading very slowly", "Low"), ("I get an error when saving changes", "Medium"),
        ("The mobile app freezes on the login screen", "High"), ("Search results are not appearing", "Medium"),
        ("The page shows a blank screen after update", "High"), ("Notifications are not working on my device", "Low"),
        ("The export button produces a corrupted file", "Medium"), ("I cannot connect the API integration", "High"),
        ("Images fail to load in the application", "Low"), ("The software keeps crashing today", "High"),
        ("I see a server error when opening reports", "Medium"), ("My browser session keeps timing out", "Low"),
        ("The latest update broke the settings page", "High"), ("Audio playback stops unexpectedly", "Medium"),
        ("The app will not install on my phone", "Medium"), ("I cannot sync data between devices", "Medium"),
        ("The website returns an error after checkout", "High"), ("Please help debug this technical issue", "Low"),
    ],
    "Account": [
        ("I cannot log in to my account", "High"), ("Please reset my password", "Medium"),
        ("My account has been locked", "High"), ("I need to change my email address", "Low"),
        ("How can I enable two factor authentication", "Low"), ("I did not receive the verification code", "Medium"),
        ("Please delete my account and personal data", "Medium"), ("Someone changed my account password", "High"),
        ("I want to update my profile information", "Low"), ("My sign in code is not arriving", "Medium"),
        ("I cannot access my old account", "High"), ("Please change the phone number on my profile", "Low"),
        ("The password reset link has expired", "Medium"), ("I suspect unauthorized account access", "High"),
        ("How do I create a new user profile", "Low"), ("My account verification is still pending", "Medium"),
        ("I am unable to sign in after changing my email", "High"), ("Please deactivate my user profile", "Low"),
        ("My account was suspended unexpectedly", "High"), ("I need help recovering account access", "Medium"),
    ],
    "Shipping": [
        ("My package has not arrived yet", "Medium"), ("The tracking number is not updating", "Low"),
        ("My order was delivered to the wrong address", "High"), ("The parcel arrived damaged", "High"),
        ("When will my order be shipped", "Low"), ("I need to change the delivery address", "Medium"),
        ("My shipment is delayed by several days", "Medium"), ("The courier lost my package", "High"),
        ("I received the wrong item in my delivery", "High"), ("Please provide a tracking link for my order", "Low"),
        ("The package is missing from my doorstep", "High"), ("Can I reschedule my delivery date", "Low"),
        ("My order has been stuck in transit", "Medium"), ("Shipping costs were added incorrectly", "Medium"),
        ("The delivery driver could not find my address", "Low"), ("I want to cancel an order before shipping", "Medium"),
        ("The box arrived open and items are missing", "High"), ("Please confirm the estimated delivery date", "Low"),
        ("My express shipment is very late", "High"), ("The tracking page shows no information", "Low"),
    ],
    "Other": [
        ("I would like to share some general feedback", "Low"), ("Where can I find your company policies", "Low"),
        ("I have a question about your services", "Low"), ("Please connect me with a support agent", "Medium"),
        ("Do you offer discounts for students", "Low"), ("I need information about your business hours", "Low"),
        ("Could you explain how your service works", "Low"), ("I want to speak to a manager", "Medium"),
        ("Can you provide details about your plans", "Low"), ("I have a suggestion for improving the product", "Low"),
        ("Please tell me how to contact your office", "Low"), ("I need help with something else", "Medium"),
        ("Where can I read the terms of service", "Low"), ("I would like to report a general concern", "Medium"),
        ("Can someone call me back about my question", "Medium"), ("Do you support customers in my region", "Low"),
        ("I have a question not covered in the help center", "Low"), ("Please send me more information", "Low"),
        ("I am unhappy and want a supervisor to respond", "High"), ("Thank you for the helpful support", "Low"),
    ],
}


def generate(path=DATA_PATH):
    rows = []
    for category, examples in EXAMPLES.items():
        for index, (text, priority) in enumerate(examples, start=1):
            rows.append({"ticket_id": f"DEMO-{category[:3].upper()}-{index:03d}", "text": text,
                         "category": category, "priority": priority})
    path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(path, index=False)
    return len(rows)


if __name__ == "__main__":
    print(f"Generated {generate()} synthetic demo tickets at {DATA_PATH}")
