"""
Comprehensive Test Suite for Multi-Stage Academic & Career Roadmaps Module
AI-Based Career Counseling and Recommendation System

Verifies:
1. Schema integrity of data/external/academic_roadmaps.json across all 6 domains and 8 CS tracks.
2. Cross-mapping of all 34 ANN-predicted career roles to academic pathways.
3. Edge-case transitions & bridge advisory logic in StageRoadmapGenerator.
4. Status codes and payload schemas for /api/roadmaps/* FastAPI endpoints.
5. NLP intent classification and entity extraction for Matric/FSc/BS roadmap queries.
"""

import os
import sys
import json
import pytest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from src.recommendation.stage_roadmaps import StageRoadmapGenerator
from src.nlp.chatbot import CareerCounselorBot, EntityExtractor
from backend.app.main import (
    get_roadmap_domains,
    get_multi_stage_domain_roadmap,
    get_personalized_roadmap,
    PersonalizedRoadmapRequest
)
from fastapi import HTTPException


# ───────────────────────────────────────────────────────────────
# 1. KNOWLEDGE BASE SCHEMA INTEGRITY TESTS
# ───────────────────────────────────────────────────────────────
def test_academic_roadmaps_schema_integrity():
    kb_path = os.path.join(BASE_DIR, 'data', 'external', 'academic_roadmaps.json')
    assert os.path.exists(kb_path), "academic_roadmaps.json file does not exist!"

    with open(kb_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    assert "domains" in data
    assert "ann_role_mapping" in data
    assert len(data["domains"]) == 6, "Expected exactly 6 major academic domains."

    # Validate Computer Science sub-tracks
    cs_domain = next((d for d in data["domains"] if d["id"] == "computer_science_it"), None)
    assert cs_domain is not None, "Computer Science domain not found in dataset!"
    assert "sub_tracks" in cs_domain
    assert len(cs_domain["sub_tracks"]) == 8, "Expected exactly 8 CS specialization sub-tracks."

    mandatory_stages = ["stage_1_matric", "stage_2_intermediate", "stage_3_bachelors", "stage_4_post_bachelors"]

    # Verify each CS track has all 4 progressive stages with required attributes
    for st in cs_domain["sub_tracks"]:
        for stage in mandatory_stages:
            assert stage in st, f"CS track {st['id']} is missing {stage}!"
            assert "title" in st[stage]
        assert "recommended_streams" in st["stage_1_matric"]
        assert "required_entry_tests" in st["stage_2_intermediate"]
        assert "relevant_degrees" in st["stage_3_bachelors"]
        assert "entry_roles" in st["stage_4_post_bachelors"]

    # Verify other 5 domains have all 4 progressive stages
    for dom in data["domains"]:
        if dom["id"] != "computer_science_it":
            for stage in mandatory_stages:
                assert stage in dom, f"Domain {dom['id']} is missing {stage}!"
                assert "title" in dom[stage]


def test_ann_34_role_cross_mapping():
    kb_path = os.path.join(BASE_DIR, 'data', 'external', 'academic_roadmaps.json')
    with open(kb_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    role_mapping = data["ann_role_mapping"]
    assert len(role_mapping) == 34, f"Expected 34 mapped roles, found {len(role_mapping)}"

    for role_name, meta in role_mapping.items():
        assert "domain_id" in meta, f"Missing domain_id for {role_name}"
        assert "recommended_degree" in meta, f"Missing recommended_degree for {role_name}"
        assert "required_intermediate_stream" in meta, f"Missing required_intermediate_stream for {role_name}"
        assert "key_skills" in meta and len(meta["key_skills"]) > 0, f"Missing key_skills for {role_name}"


# ───────────────────────────────────────────────────────────────
# 2. EDGE-CASE TRANSITIONS & BRIDGE ADVISORY TESTS
# ───────────────────────────────────────────────────────────────
def test_pre_medical_to_ai_bridge_rule():
    gen = StageRoadmapGenerator()
    res = gen.generate_personalized_roadmap(
        current_education_level="intermediate",
        academic_background="fsc_pre_med",
        target_domain="ai_ml"
    )

    assert res["target_domain"]["sub_track"]["id"] == "ai_ml"
    assert res["bridge_advisory"]["status"] == "bridge_required"
    assert res["bridge_advisory"]["rules_count"] >= 1
    assert "Deficiency Math" in res["bridge_advisory"]["rules"][0]["rule_type"]

    # Progression should start from stage 2 (intermediate) forward: 3 stages total
    assert len(res["sliced_progression"]) == 3
    assert res["sliced_progression"][0]["stage_id"] == "stage_2_intermediate"
    assert res["sliced_progression"][0]["is_current"] is True


def test_matric_to_fullstack_progression():
    gen = StageRoadmapGenerator()
    res = gen.generate_personalized_roadmap(
        current_education_level="matric",
        academic_background="general",
        target_domain="fullstack_web"
    )

    # Starting from Matric should include all 4 sequential stages
    assert len(res["sliced_progression"]) == 4
    assert res["sliced_progression"][0]["stage_id"] == "stage_1_matric"
    assert res["sliced_progression"][0]["is_current"] is True
    assert res["sliced_progression"][3]["stage_id"] == "stage_4_post_bachelors"


def test_dae_technology_quota_bridge():
    gen = StageRoadmapGenerator()
    res = gen.generate_personalized_roadmap(
        current_education_level="intermediate",
        academic_background="dae",
        target_domain="cloud_devops"
    )
    assert res["bridge_advisory"]["status"] == "quota_bridge"
    assert "DAE" in res["bridge_advisory"]["rules"][0]["rule_type"]


def test_pre_eng_to_medical_bridge():
    gen = StageRoadmapGenerator()
    res = gen.generate_personalized_roadmap(
        current_education_level="intermediate",
        academic_background="fsc_pre_eng",
        target_domain="medical_allied_health"
    )
    assert res["bridge_advisory"]["status"] == "ineligible_or_additional_bio"
    assert "Biology" in res["bridge_advisory"]["rules"][0]["rule_type"]


# ───────────────────────────────────────────────────────────────
# 3. FASTAPI ROADMAP ENDPOINTS TESTS
# ───────────────────────────────────────────────────────────────
def test_api_roadmaps_endpoints():
    domains = get_roadmap_domains()
    assert len(domains) == 6

    # Test CS detail with sub-track
    cs_detail = get_multi_stage_domain_roadmap("computer_science_it", sub_track="cybersecurity")
    assert cs_detail["domain_id"] == "computer_science_it"
    assert cs_detail["sub_track"]["id"] == "cybersecurity"
    assert "stage_3_bachelors" in cs_detail["stages"]

    # Test Non-CS domain detail
    law_detail = get_multi_stage_domain_roadmap("law_civil_services_social_sciences")
    assert law_detail["domain_id"] == "law_civil_services_social_sciences"
    assert "stage_1_matric" in law_detail["stages"]

    # Test stage query filtering
    matric_only = get_multi_stage_domain_roadmap("engineering_architecture", stage="matric")
    assert "stage_1_matric" in matric_only["stages"]
    assert "stage_2_intermediate" not in matric_only["stages"]

    # Test invalid domain raises 404
    with pytest.raises(HTTPException):
        get_multi_stage_domain_roadmap("non_existent_domain_xyz")


def test_api_personalized_roadmap_endpoint():
    req = PersonalizedRoadmapRequest(
        current_education_level="bachelors",
        academic_background="ics",
        ann_predicted_role="Software Engineer",
        student_skills=["Python", "SQL", "Git"]
    )
    res = get_personalized_roadmap(req)
    assert res["target_role"] == "Software Engineer"
    assert len(res["sliced_progression"]) == 2 # bachelors + post_bachelors
    assert res["skill_gap_analysis"] is not None
    assert "matched_skills" in res["skill_gap_analysis"]


# ───────────────────────────────────────────────────────────────
# 4. NLP CHATBOT STAGE & ROADMAP INTENT TESTS
# ───────────────────────────────────────────────────────────────
def test_nlp_roadmap_stage_intents():
    bot = CareerCounselorBot()

    # Query 1: Stage-wise roadmap inquiry
    intent, _ = bot.classifier.predict("what should i do after matric for ai")
    assert intent == "roadmap_by_stage"

    # Query 2: Pre-medical to software transition
    intent, _ = bot.classifier.predict("i am an fsc pre medical student how do i become a web developer")
    assert intent == "roadmap_by_stage"

    # Query 3: Domain comparison
    intent, _ = bot.classifier.predict("compare cybersecurity vs cloud devops")
    assert intent == "domain_comparison"

    # Query 4: Post-Bachelor's guidance
    intent, _ = bot.classifier.predict("what should i do after graduation masters or job")
    assert intent == "post_bachelor_guidance"

    # Test entity extraction of education stage & target field
    ex = EntityExtractor()
    ent = ex.extract("I am an FSc Pre-Medical student wanting to get into Machine Learning")
    assert ent["education_stage"] == "intermediate"
    assert ent["target_field"] == "ai_ml"

    # Test structured roadmap card generation in respond()
    res = bot.respond("What is the roadmap after Matric for AI?")
    assert res["roadmap_card"] is not None
    assert res["roadmap_card"]["first_stage"]["stage_id"] == "stage_1_matric"
    assert "Recommended Immediate Step" in res["response"] or "Immediate Stage" in res["response"]
