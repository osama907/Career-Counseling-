"""
Phase 7: Career Knowledge Base
AI-Based Career Counseling and Recommendation System

Covers all 34 career categories present in the dataset.
Information loaded from data/external/career_knowledge_base.json.
"""

import os
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KB_PATH  = os.path.join(BASE_DIR, 'data', 'external', 'career_knowledge_base.json')

def load_kb():
    if os.path.exists(KB_PATH):
        with open(KB_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

CAREER_KNOWLEDGE_BASE = load_kb()

def get_career_info(career_name: str) -> dict:
    name_lower = career_name.lower().strip()
    for key, info in CAREER_KNOWLEDGE_BASE.items():
        if key.lower() == name_lower:
            return info
    return {}

def get_all_careers() -> list:
    return list(CAREER_KNOWLEDGE_BASE.keys())

def get_roadmap(career_name: str, level: str = 'beginner') -> list:
    info = get_career_info(career_name)
    if not info:
        return []
    return info.get('roadmap', {}).get(level, [])

def get_required_skills(career_name: str) -> dict:
    info = get_career_info(career_name)
    if not info:
        return {}
    return {
        'technical': info.get('technical_skills', []),
        'soft':      info.get('soft_skills', [])
    }

def skill_gap_analysis(career_name: str, student_skills: list) -> dict:
    required = get_required_skills(career_name)
    all_required = required.get('technical', []) + required.get('soft', [])

    student_lower   = [s.lower() for s in student_skills]
    matched_skills  = []
    missing_skills  = []

    for skill in all_required:
        matched = any(word in skill.lower() for word in student_lower) or \
                  any(word in s for s in student_lower for word in skill.lower().split())
        if matched:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    return {
        'career':          career_name,
        'matched_skills':  matched_skills,
        'missing_skills':  missing_skills,
        'match_rate':      len(matched_skills) / len(all_required) if all_required else 0,
        'disclaimer':      'Skill gap analysis is based on keyword matching and self-reported skills. '
                           'Professional skill assessment requires practical evaluation.'
    }

if __name__ == '__main__':
    careers = get_all_careers()
    print(f"Total careers loaded in Knowledge Base: {len(careers)}")
    print("Sample:", careers[:5])
