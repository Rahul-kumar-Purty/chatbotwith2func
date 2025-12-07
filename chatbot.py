class Chatbot:
    def __init__(self):
        self.history = []
    
    def add_message(self, role, message):
        self.history.append(f"{role}: {message}")
    
    def get_full_conversation(self):
        return "\n".join(self.history)
    
    def generate_response(self, user_message):
        """Improved response logic with more patterns."""
        message_lower = user_message.lower()
        
        # Pattern matching for better responses
        if any(word in message_lower for word in ['hello', 'hi', 'hey']):
            return "Hello! How are you doing today?"
        
        elif any(word in message_lower for word in ['bye', 'goodbye', 'quit']):
            return "Goodbye! Thanks for chatting."
        
        elif any(word in message_lower for word in ['help', 'how']):
            return "I'm here to listen. What's bothering you or what would you like to talk about?"
        
        elif any(word in message_lower for word in ['good', 'great', 'love', 'happy']):
            return "That's wonderful to hear! What made you feel that way?"
        
        elif any(word in message_lower for word in ['bad', 'terrible', 'hate', 'angry', 'disappoint']):
            return "I'm really sorry to hear that. Can you tell me more about what happened?"
        
        elif 'service' in message_lower or 'product' in message_lower:
            return "I understand your experience with our service. What specifically didn't meet your expectations?"
        
        elif any(word in message_lower for word in ['thank', 'thanks']):
            return "You're welcome! Is there anything else I can help with?"
        
        # Fallback with variety
        fallbacks = [
            "I see. Can you tell me more about that?",
            "That makes sense. What happened next?",
            "Interesting. How did that make you feel?",
            "Got it. Anything else on your mind?",
            "Thanks for sharing. What would you like to talk about next?"
        ]
        import random
        return random.choice(fallbacks)

#for tier2 assignment
    def get_user_messages(self):
        """Tier 2: Extract only user messages."""
        user_msgs = []
        for line in self.history:
            if line.startswith("User:"):
                user_msgs.append(line[5:].strip())
        return user_msgs
