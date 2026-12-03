
# Example medicine catalog for testing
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
    }
}


def get_medicine_details(medicine_name):

    return MEDICINES.get(medicine_name.strip().lower())


def save_order(order):

    # Connect this function to your Django database.
    # Save the approved order using your Order model.

    print("Order saved:", order)
