"""Sentiment analysis for NFT projects"""

import logging
from typing import Dict, Any, Tuple
from textblob import TextBlob

logger = logging.getLogger(__name__)


class SentimentAnalyzer:
    """Analyze sentiment from social data"""
    
    @staticmethod
    def analyze_text(text: str) -> Dict[str, Any]:
        """
        Analyze sentiment of text
        
        Args:
            text: Text to analyze
        
        Returns:
            Dictionary with sentiment data
        """
        try:
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity  # -1 to 1
            subjectivity = blob.sentiment.subjectivity  # 0 to 1
            
            # Classify sentiment
            if polarity > 0.1:
                label = 'positive'
            elif polarity < -0.1:
                label = 'negative'
            else:
                label = 'neutral'
            
            return {
                'polarity': round(polarity, 3),
                'subjectivity': round(subjectivity, 3),
                'label': label,
                'confidence': round(abs(polarity), 3)
            }
        
        except Exception as e:
            logger.error(f"Error analyzing sentiment: {str(e)}")
            return {
                'polarity': 0.0,
                'subjectivity': 0.5,
                'label': 'neutral',
                'confidence': 0.0
            }
    
    @staticmethod
    def analyze_multiple(texts: list) -> Dict[str, Any]:
        """
        Analyze sentiment of multiple texts
        
        Args:
            texts: List of texts to analyze
        
        Returns:
            Aggregated sentiment data
        """
        if not texts:
            return {
                'avg_polarity': 0.0,
                'avg_subjectivity': 0.5,
                'dominant_label': 'neutral',
                'positive_count': 0,
                'negative_count': 0,
                'neutral_count': 0,
            }
        
        sentiments = [SentimentAnalyzer.analyze_text(text) for text in texts]
        
        positive_count = sum(1 for s in sentiments if s['label'] == 'positive')
        negative_count = sum(1 for s in sentiments if s['label'] == 'negative')
        neutral_count = sum(1 for s in sentiments if s['label'] == 'neutral')
        
        avg_polarity = sum(s['polarity'] for s in sentiments) / len(sentiments)
        avg_subjectivity = sum(s['subjectivity'] for s in sentiments) / len(sentiments)
        
        # Determine dominant sentiment
        if positive_count > negative_count and positive_count > neutral_count:
            dominant_label = 'positive'
        elif negative_count > positive_count and negative_count > neutral_count:
            dominant_label = 'negative'
        else:
            dominant_label = 'neutral'
        
        return {
            'avg_polarity': round(avg_polarity, 3),
            'avg_subjectivity': round(avg_subjectivity, 3),
            'dominant_label': dominant_label,
            'positive_count': positive_count,
            'negative_count': negative_count,
            'neutral_count': neutral_count,
            'total_texts': len(texts),
        }
    
    @staticmethod
    def detect_scam_signals(text: str) -> Dict[str, Any]:
        """
        Detect potential scam signals in text
        
        Args:
            text: Text to analyze
        
        Returns:
            Dictionary with scam risk indicators
        """
        text_lower = text.lower()
        
        scam_keywords = [
            'guaranteed', 'guaranteed profit', 'no risk', 'free money',
            'get rich quick', 'easy money', 'limited time', 'act now',
            'urgent', 'exclusive', 'secret', 'hidden', 'anonymous team',
            'rug pull', 'scam', 'fake', 'fraud'
        ]
        
        risk_score = 0
        detected_keywords = []
        
        for keyword in scam_keywords:
            if keyword in text_lower:
                risk_score += 1
                detected_keywords.append(keyword)
        
        # Normalize risk score to 0-100
        risk_percentage = min((risk_score / len(scam_keywords)) * 100, 100)
        
        return {
            'risk_score': round(risk_percentage, 2),
            'risk_level': 'high' if risk_percentage > 60 else 'medium' if risk_percentage > 30 else 'low',
            'detected_keywords': detected_keywords,
            'keyword_count': len(detected_keywords),
        }
