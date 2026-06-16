# backend/chatbot.py

def get_chatbot_response(message):
    msg = message.lower()
    
    if "hello" in msg or "hi" in msg:
        return "Hello! How can I help you find your next smartphone today?"
        
    elif "budget" in msg or "cheap" in msg or "price" in msg:
        return "We have smartphones divided into 3 price ranges: Budget (Under ₹20k), Mid-Range (₹20k-₹50k), and Premium Flagships (Above ₹50k). You can select a tier from the dropdown menu above to filter them instantly!"
        
    elif "ram" in msg:
        return "For smooth performance and multi-tasking, I recommend looking for devices with at least 8 GB RAM or 12 GB RAM models. You can type '8 GB' in the RAM filter box above."
        
    elif "camera" in msg or "photography" in msg:
        return "If camera quality is your main priority, look for phones featuring 50 MP or 108 MP rear sensors. Enter the megapixels in the camera filter array above to explore top camera setups!"
        
    elif "battery" in msg or "backup" in msg:
        return "Most modern devices on our grid come with a massive 5000 mAh battery capacity to ensure full day-long active node execution."
        
    else:
        return "That's an interesting question! You can use our specialized filter panel at the top to refine the smartphone database grid by Brand, Model, RAM, and Camera properties in real-time."