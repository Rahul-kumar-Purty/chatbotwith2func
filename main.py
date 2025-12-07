from chatbot import Chatbot  # Add this import if chatbot is defined in chatbot.py
from sentiment import SentimentAnalyzer  # Add this import if SentimentAnalyzer is defined in sentiment.py

def main():
    bot = Chatbot()
    analyzer = SentimentAnalyzer()
    
    print("Chatbot (type 'quit' to end):")
    bot.add_message("Bot", "Hello! Let's chat. Type 'quit' when done.")
    
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == 'quit':
            break
            
        bot.add_message("User", user_input)
        response = bot.generate_response(user_input)
        bot.add_message("Bot", response)
        print(f"Bot: {response}")
    
    # Tier 1: Full conversation
    full_conversation = bot.get_full_conversation()
    sentiment_t1, desc_t1 = analyzer.analyze_conversation(full_conversation)
    
    # Tier 2: Message-level + trend
    user_messages = bot.get_user_messages()
    message_sentiments = analyzer.analyze_message_level(user_messages)
    trend = analyzer.analyze_trend(message_sentiments)
    
    print("\n" + "="*60)
    print("TIER 1 + TIER 2 COMPLETE ANALYSIS")
    print("="*60)
    
    print("FULL CONVERSATION:")
    print(full_conversation)
    print(f"\n TIER 1 - Overall: {sentiment_t1}")
    print(f"   Emotional direction: {desc_t1}")
    
    print("\n TIER 2 - Message-Level:")
    print("-" * 40)
    for item in message_sentiments:
        print(f"User: {item['message']}")
        print(f"Sentiment: {item['sentiment']} (polarity: {item['polarity']})")
        print()
    
    print(f"Mood Trend: {trend}")
    print("="*60)

if __name__ == "__main__":
    main()
