
import uuid
from langgraph.types import Command
from graph import graph

while True:
    msg = input("\nShopkeeper (or 'quit'): ").strip()

    if msg.lower() == "quit":
        print("Pharmacy AI Agent stopped.")
        break

    # One thread per order conversation
    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:
        # Send shopkeeper's request to the pharmacy agent
        result = graph.invoke(
            {"message": msg},
            config
        )

        # Check whether admin approval is required
        if "__interrupt__" in result:

            order = result["__interrupt__"][0].value["order"]

            print("\n========== ADMIN APPROVAL ==========")
            print(f"Shopkeeper: {order['shopkeeper']}")
            print(f"Medicine: {order['medicine']}")
            print(f"Quantity: {order['qty']}")
            print(f"Order Date: {order['date']}")
            print(f"Total Amount: Rs. {order['total']}")

            answer = input("\nApprove this order? (yes/no): ").strip()

            # Resume the interrupted workflow
            result = graph.invoke(
                Command(resume=answer),
                config
            )

        print("\nPharmacy AI Agent:", result["reply"])

    except Exception as e:
        print("\nPharmacy AI Agent: Sorry, I couldn't process your request.")
        print("Please provide the medicine name and quantity.")
        print("Error:", e)
