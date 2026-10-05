from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "support_tickets.csv"
REPORTS_PATH = ROOT / "reports"
MAX_TICKET_LENGTH = 5000
CATEGORIES = ["Billing", "Technical", "Account", "Shipping", "Other"]
PRIORITIES = ["Low", "Medium", "High"]
TEAM_BY_CATEGORY = {
    "Billing": "Finance", "Technical": "Technical Support",
    "Account": "Account Support", "Shipping": "Logistics", "Other": "General Support",
}
