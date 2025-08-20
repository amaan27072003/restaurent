def calculate_bill(items, discount_rate=0):
    """
    Calculates the subtotal, GST, and final total for a list of items.
    
    Args:
        items (list): A list of dictionaries, where each dict has
                      'item_name', 'price', 'quantity', and 'gst_rate'.
        discount_rate (float): The discount percentage to apply (e.g., 10 for 10%).

    Returns:
        A dictionary with 'subtotal', 'gst', 'discount', and 'total'.
    """
    subtotal = 0
    total_gst = 0

    for item in items:
        # Validate that required keys exist
        if not all(key in item for key in ['price', 'quantity', 'gst_rate']):
            raise ValueError("Item dictionary must contain 'price', 'quantity', and 'gst_rate'.")
        
        item_price = item['price'] * item['quantity']
        subtotal += item_price
        
        gst_amount = item_price * (item['gst_rate'] / 100)
        total_gst += gst_amount

    # Apply discount to the subtotal
    discount_amount = subtotal * (discount_rate / 100)
    final_total = subtotal + total_gst - discount_amount

    return {
        'subtotal': subtotal,
        'gst': total_gst,
        'discount': discount_amount,
        'total': final_total
    }