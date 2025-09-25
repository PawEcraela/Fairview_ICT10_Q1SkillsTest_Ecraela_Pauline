from pyscript import document

def generate_message(event):
    name = document.getElementById("customer_name").value 
    phone = document.getElementById("phone_number").value
    address = document.getElementById("delivery_address").value

    checked_boxes = document.querySelectorAll('input[type="checkbox"]:checked')
    selected_products = [box.value for box in checked_boxes]

    products_text = "\n".join(f"- {p}" for p in selected_products) if selected_products else "No products selected."

    Information = f"""Customer Details
Customer name: {name}
Delivery address: {address}
Phone number: {phone}

Products Ordered:
{products_text}

Order for {name} at {address}, contact number: {phone}.
Thank you for shopping with us!!"""

    output_div = document.getElementById("output")
    output_div.innerText = Information
