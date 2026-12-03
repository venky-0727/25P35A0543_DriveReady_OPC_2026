
import csv
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)


# Sample pharmacy inventory for testing
MEDICINES = {
    "paracetamol": {
        "name": "Paracetamol",
        "price": 5,
        "stock": 100
    },
    "dolo 650": {
        "name": "Dolo 650",
        "price": 10,
        "stock": 50
    },
    "cetirizine": {
        "name": "Cetirizine",
        "price": 3,
        "stock": 80
    },
    "azithromycin": {
        "name": "Azithromycin",
        "price": 15,
        "stock": 40
    }
}


# Get medicine details
def get_medicine_details(medicine_name: str) -> dict | None:
    """Check medicine price and available stock."""

    return MEDICINES.get(medicine_name.strip().lower())


# Save approved medicine order
def save_order(
    order: dict,
    path: str = "data/pharmacy_orders.csv"
) -> None:
    """Append one approved pharmacy order to CSV."""

    os.makedirs("data", exist_ok=True)

    is_new = not os.path.exists(path)

    fields = [
        "shopkeeper",
        "medicine",
        "qty",
        "date",
        "total"
    ]

    with open(path, "a", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fields
        )

        if is_new:
            writer.writeheader()

        writer.writerow({
            field: order.get(field, "")
            for field in fields
        })

    # Update demo stock after saving
    medicine_key = order["medicine"].strip().lower()

    if medicine_key in MEDICINES:
        MEDICINES[medicine_key]["stock"] -= order["qty"]

    print("Pharmacy order saved successfully!")
