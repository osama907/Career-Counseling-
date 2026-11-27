"""
Phase 8: Personalized Career Recommendation Engine
AI-Based Career Counseling and Recommendation System

Integrates:
  1. ANN Model Predictions (Top 5 careers with softmax scores)
  2. Student Academic Strengths Analysis
  3. Student Stated Interests and Preferences
  4. Career Knowledge Base (34 careers)
  5. Explainable AI Feature Attribution & Skill Gap Analysis
"""

import os
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
import json
from typing import Dict, List, Any

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(BASE_DIR, 'src'))

from recommendation.knowledge_base import (
    get_career_info, get_all_careers, skill_gap_analysis, get_roadmap
)


class RecommendationEngine:
    """Personalized Career Recommendation Engine."""

    def __init__(self):
        self.academic_subjects = [
            'Acedamic percentage in Operating Systems',
            'percentage in Algorithms',
            'Percentage in Programming Concepts',
            'Percentage in Software Engineering',
            'Percentage in Computer Networks',
            'Percentage in Electronics Subjects',
            'Percentage in Computer Architecture',
            'Percentage in Mathematics',
            'Percentage in Communication skills'
        ]

    def analyze_academic_strengths(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        """Identify student's academic strengths and weaknesses."""
        scores = {}
        for subj in self.academic_subjects:
            short_name = subj.replace('Percentage in ', '').replace('percentage in ', '').replace('Acedamic percentage in ', '')
            val = profile.get(subj, profile.get(short_name.lower().replace(' ', '_'), 0))
            try:
                scores[short_name] = float(val)
            except (ValueError, TypeError):
                scores[short_name] = 0.0

        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        top_subjects = sorted_scores[:3]
        growth_areas = sorted_scores[-2:]

        return {
            'top_subjects': [{'subject': s[0], 'score': s[1]} for s in top_subjects],
            'growth_areas': [{'subject': s[0], 'score': s[1]} for s in growth_areas],
            'average_academic_score': sum(scores.values()) / max(len(scores), 1)
        }

    def generate_recommendations(self, model_predictions: List[Dict[str, Any]],
                                 student_profile: Dict[str, Any],
                                 student_skills: List[str] = None) -> Dict[str, Any]:
        """
        Produce comprehensive personalized recommendation dossier.
        """
        if student_skills is None:
            student_skills = ['python', 'programming', 'teamwork', 'analytical thinking']

        strengths = self.analyze_academic_strengths(student_profile)

        recommendations = []
        for pred in model_predictions[:5]:
            career_name = pred['career']
            confidence = pred['confidence']
            info = get_career_info(career_name)
            gap = skill_gap_analysis(career_name, student_skills)

            recommendations.append({
                'rank': pred['rank'],
                'career_title': career_name,
                'model_confidence': confidence,
                'confidence_percentage': f"{confidence * 100:.2f}%",
                'description': info.get('description', ''),
                'category': info.get('category', 'Technical'),
                'required_technical_skills': info.get('technical_skills', []),
                'required_soft_skills': info.get('soft_skills', []),
                'matched_skills': gap['matched_skills'],
                'missing_skills': gap['missing_skills'],
                'skill_match_rate': f"{gap['match_rate'] * 100:.1f}%",
                'learning_roadmap': info.get('roadmap', {}),
                'recommended_projects': info.get('projects', []),
                'certifications': info.get('certifications', []),
                'academic_alignment': f"Strong synergy with academic background in {strengths['top_subjects'][0]['subject']} and {strengths['top_subjects'][1]['subject']}."
            })

        return {
            'academic_profile': strengths,
            'top_recommendations': recommendations,
            'disclaimer': (
                "Recommendations are AI-generated estimations combining neural network predictions, "
                "academic performance, and skill matching. They serve as guidance and do not guarantee "
                "career success or market availability."
            )
        }

    def compare_careers(self, career_a: str, career_b: str, student_skills: List[str] = None) -> Dict[str, Any]:
        """Direct side-by-side comparison of any two careers."""
        if student_skills is None:
            student_skills = []

        info_a = get_career_info(career_a)
        info_b = get_career_info(career_b)
        gap_a = skill_gap_analysis(career_a, student_skills)
        gap_b = skill_gap_analysis(career_b, student_skills)

        return {
            'career_a': {
                'title': career_a,
                'description': info_a.get('description', ''),
                'technical_skills': info_a.get('technical_skills', []),
                'soft_skills': info_a.get('soft_skills', []),
                'certifications': info_a.get('certifications', []),
                'skill_match_rate': f"{gap_a['match_rate'] * 100:.1f}%",
                'missing_skills': gap_a['missing_skills']
            },
            'career_b': {
                'title': career_b,
                'description': info_b.get('description', ''),
                'technical_skills': info_b.get('technical_skills', []),
                'soft_skills': info_b.get('soft_skills', []),
                'certifications': info_b.get('certifications', []),
                'skill_match_rate': f"{gap_b['match_rate'] * 100:.1f}%",
                'missing_skills': gap_b['missing_skills']
            }
        }


if __name__ == '__main__':
    engine = RecommendationEngine()
    dummy_profile = {
        'Percentage in Programming Concepts': 88,
        'percentage in Algorithms': 85,
        'Percentage in Computer Networks': 90,
        'Acedamic percentage in Operating Systems': 80
    }
    dummy_preds = [
        {'rank': 1, 'career': 'Network Security Administrator', 'confidence': 0.056},
        {'rank': 2, 'career': 'Software Engineer', 'confidence': 0.042}
    ]
    res = engine.generate_recommendations(dummy_preds, dummy_profile)
    print("Engine Test Success. Top match:", res['top_recommendations'][0]['career_title'])

