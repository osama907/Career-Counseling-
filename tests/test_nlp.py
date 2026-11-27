"""
Unit Test: NLP Chatbot & Intent Classification
"""

import os
import sys
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, 'src'))

from nlp.chatbot import CareerCounselorBot

def test_nlp_intent_predictions():
    bot = CareerCounselorBot()

    # Test greeting
    intent, conf = bot.classifier.predict("hello there")
    assert intent == "greeting"
    assert conf > 0.3

    # Test skill inquiry
    intent, conf = bot.classifier.predict("what skills do i need for software engineering")
    assert intent == "skill_development"
    assert conf > 0.3

    # Test comparison
    intent, conf = bot.classifier.predict("what is the difference between a data scientist and ai engineer")
    assert intent == "career_comparison"

    # Test chatbot response generation
    res = bot.respond("Hello!")
    assert "response" in res
    assert len(res["response"]) > 0

    # Test entity extraction
    entities = bot.extractor.extract("Tell me about software engineering and mathematics")
    assert "software engineer" in entities["careers"] or "software engineering" in entities["subjects"]

if __name__ == '__main__':
    test_nlp_intent_predictions()
    print("NLP tests passed.")

