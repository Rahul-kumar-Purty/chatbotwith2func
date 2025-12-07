from textblob import TextBlob

class SentimentAnalyzer:
    def analyze_conversation(self, conversation_text):
        """Tier 1: Full conversation sentiment."""
        blob = TextBlob(conversation_text)
        polarity = blob.sentiment.polarity
        
        if polarity > 0.1:
            return "Positive", "generally positive tone"
        elif polarity < -0.1:
            return "Negative", "general dissatisfaction"
        else:
            return "Neutral", "mixed or neutral sentiment"
    
    def analyze_message_level(self, user_messages):
        """Tier 2: Individual message sentiment."""
        results = []
        for msg in user_messages:
            blob = TextBlob(msg)
            polarity = blob.sentiment.polarity
            
            if polarity > 0.1:
                sentiment = "Positive"
            elif polarity < -0.1:
                sentiment = "Negative"
            else:
                sentiment = "Neutral"
            
            results.append({
                'message': msg,
                'sentiment': sentiment,
                'polarity': round(polarity, 2)
            })
        return results
    
    def analyze_trend(self, message_sentiments):
        """Tier 2 Bonus: Mood trend summary."""
        neg_count = sum(1 for s in message_sentiments if s['sentiment'] == 'Negative')
        pos_count = sum(1 for s in message_sentiments if s['sentiment'] == 'Positive')
        
        if neg_count > pos_count:
            return "Mood trended negative → dissatisfaction grew"
        elif pos_count > neg_count:
            return "Mood improved → positive shift detected"
        else:
            return "Mood stayed balanced → mixed emotions"
