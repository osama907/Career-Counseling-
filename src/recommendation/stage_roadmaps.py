"""
Stage-Aware Academic & Career Roadmap Engine
AI-Based Career Counseling and Recommendation System

Provides dynamic multi-stage progression (Matric -> Intermediate -> Bachelor's -> Post-Bachelor's)
with domain filtering, CS sub-tracks, bridge rule injection, and skill-gap integration.
"""

import os
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
import json
from typing import Dict, List, Optional, Any

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROADMAPS_JSON_PATH = os.path.join(BASE_DIR, 'data', 'external', 'academic_roadmaps.json')


class StageRoadmapGenerator:
    """
    Generates personalized multi-stage academic and career roadmaps
    tailored to a student's current educational level, academic stream,
    and target career or domain.
    """

    STAGE_ORDER = ['stage_1_matric', 'stage_2_intermediate', 'stage_3_bachelors', 'stage_4_post_bachelors']
    STAGE_KEYS_MAP = {
        'matric': 'stage_1_matric',
        'intermediate': 'stage_2_intermediate',
        'fsc': 'stage_2_intermediate',
        'ics': 'stage_2_intermediate',
        'bachelors': 'stage_3_bachelors',
        'bs': 'stage_3_bachelors',
        'post_bachelors': 'stage_4_post_bachelors',
        'graduate': 'stage_4_post_bachelors'
    }

    def __init__(self, data_path: Optional[str] = None):
        self.data_path = data_path or ROADMAPS_JSON_PATH
        self.data = self._load_data()
        self.domains = {d['id']: d for d in self.data.get('domains', [])}
        self.ann_role_mapping = self.data.get('ann_role_mapping', {})

    def _load_data(self) -> Dict[str, Any]:
        if os.path.exists(self.data_path):
            with open(self.data_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"domains": [], "ann_role_mapping": {}, "metadata": {}}

    def get_all_domains(self) -> List[Dict[str, Any]]:
        """Returns summary list of all domains and their CS sub-tracks."""
        summaries = []
        for d in self.data.get('domains', []):
            summary = {
                "id": d["id"],
                "name": d["name"],
                "icon": d.get("icon", "🎯"),
                "description": d.get("description", ""),
                "authority": d.get("authority", ""),
                "salary_range": d.get("salary_range", ""),
                "has_sub_tracks": bool(d.get("sub_tracks")),
                "sub_tracks": [
                    {"id": st["id"], "name": st["name"], "tagline": st.get("tagline", "")}
                    for st in d.get("sub_tracks", [])
                ] if d.get("sub_tracks") else []
            }
            summaries.append(summary)
        return summaries

    def get_domain_detail(
        self,
        domain_id: str,
        sub_track_id: Optional[str] = None,
        stage: Optional[str] = None
    ) -> Optional[Dict[str, Any]]:
        """
        Retrieves detailed domain roadmap. If domain is computer_science_it,
        can resolve to specific sub-track.
        """
        domain = self.domains.get(domain_id)
        if not domain:
            return None

        target_roadmap: Dict[str, Any] = {}
        sub_track_info: Optional[Dict[str, Any]] = None

        sub_track_id_clean = sub_track_id if isinstance(sub_track_id, str) else None

        if domain_id == "computer_science_it" and domain.get("sub_tracks"):
            sub_tracks = {st["id"]: st for st in domain["sub_tracks"]}
            selected_st = sub_tracks.get(sub_track_id_clean) or domain["sub_tracks"][0]
            sub_track_info = {
                "id": selected_st["id"],
                "name": selected_st["name"],
                "tagline": selected_st.get("tagline", "")
            }
            target_roadmap = selected_st
        else:
            target_roadmap = domain

        stages_dict = {
            "stage_1_matric": target_roadmap.get("stage_1_matric"),
            "stage_2_intermediate": target_roadmap.get("stage_2_intermediate"),
            "stage_3_bachelors": target_roadmap.get("stage_3_bachelors"),
            "stage_4_post_bachelors": target_roadmap.get("stage_4_post_bachelors"),
        }

        if stage and isinstance(stage, str):
            normalized_stage = self.STAGE_KEYS_MAP.get(stage.lower(), stage)
            if normalized_stage in stages_dict:
                stages_dict = {normalized_stage: stages_dict[normalized_stage]}

        return {
            "domain_id": domain["id"],
            "domain_name": domain["name"],
            "icon": domain.get("icon", "🎯"),
            "authority": domain.get("authority", ""),
            "salary_range": domain.get("salary_range", ""),
            "sub_track": sub_track_info,
            "all_sub_tracks": [
                {"id": st["id"], "name": st["name"], "tagline": st.get("tagline", "")}
                for st in domain.get("sub_tracks", [])
            ] if domain.get("sub_tracks") else [],
            "stages": stages_dict
        }

    def generate_personalized_roadmap(
        self,
        current_education_level: str,
        academic_background: Optional[str] = None,
        target_domain: Optional[str] = None,
        ann_predicted_role: Optional[str] = None,
        student_skills: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Dynamically slices and customizes the roadmap from the user's current stage forward,
        injecting bridge rules and calculating skill gaps.
        """
        current_level_norm = current_education_level.lower().strip()
        start_stage_key = self.STAGE_KEYS_MAP.get(current_level_norm, 'stage_3_bachelors')
        start_index = self.STAGE_ORDER.index(start_stage_key) if start_stage_key in self.STAGE_ORDER else 0

        # Determine target domain and sub-track
        resolved_domain_id = "computer_science_it"
        resolved_sub_track_id = "ai_ml"
        role_metadata = None

        if ann_predicted_role and ann_predicted_role in self.ann_role_mapping:
            role_metadata = self.ann_role_mapping[ann_predicted_role]
            resolved_domain_id = role_metadata.get("domain_id", "computer_science_it")
            resolved_sub_track_id = role_metadata.get("sub_track_id") or "ai_ml"
        elif target_domain:
            td_lower = target_domain.lower().strip()
            # Match directly or by keyword
            for d_id in self.domains:
                if d_id == td_lower or td_lower in d_id:
                    resolved_domain_id = d_id
                    break
            # Match CS sub-tracks
            if resolved_domain_id == "computer_science_it" and self.domains.get("computer_science_it"):
                for st in self.domains["computer_science_it"].get("sub_tracks", []):
                    if st["id"] == td_lower or td_lower in st["id"] or td_lower in st["name"].lower():
                        resolved_sub_track_id = st["id"]
                        break

        # Fetch detail for this target
        detail = self.get_domain_detail(resolved_domain_id, sub_track_id=resolved_sub_track_id)
        if not detail:
            resolved_domain_id = "computer_science_it"
            resolved_sub_track_id = "ai_ml"
            detail = self.get_domain_detail("computer_science_it", "ai_ml")

        all_stages = detail["stages"]

        # Slice from current stage forward
        sliced_stages = []
        for i in range(start_index, len(self.STAGE_ORDER)):
            stage_key = self.STAGE_ORDER[i]
            stage_data = all_stages.get(stage_key)
            if stage_data:
                sliced_stages.append({
                    "stage_id": stage_key,
                    "stage_index": i + 1,
                    "is_current": (i == start_index),
                    "data": stage_data
                })

        # Inject Bridge & Deficiency Advisory Rules
        bridge_advisory = self._calculate_bridge_advisory(
            current_level=current_level_norm,
            background=(academic_background or '').lower().strip(),
            domain_id=resolved_domain_id,
            sub_track_id=resolved_sub_track_id
        )

        # Skill gap analysis if student skills provided
        skill_analysis = None
        if student_skills and role_metadata and role_metadata.get("key_skills"):
            target_skills = role_metadata["key_skills"]
            student_skills_lower = [s.lower() for s in student_skills]
            matched = [s for s in target_skills if any(w in s.lower() for w in student_skills_lower)]
            missing = [s for s in target_skills if s not in matched]
            match_rate = len(matched) / len(target_skills) if target_skills else 0.0
            skill_analysis = {
                "matched_skills": matched,
                "missing_skills": missing,
                "match_rate": round(match_rate * 100, 1),
                "total_target_skills": len(target_skills)
            }

        return {
            "target_role": ann_predicted_role,
            "target_domain": {
                "id": resolved_domain_id,
                "name": detail["domain_name"],
                "icon": detail["icon"],
                "authority": detail["authority"],
                "salary_range": detail["salary_range"],
                "sub_track": detail.get("sub_track")
            },
            "current_stage": {
                "level": current_education_level,
                "background": academic_background or "general",
                "stage_key": start_stage_key
            },
            "bridge_advisory": bridge_advisory,
            "skill_gap_analysis": skill_analysis,
            "sliced_progression": sliced_stages
        }

    def _calculate_bridge_advisory(
        self,
        current_level: str,
        background: str,
        domain_id: str,
        sub_track_id: Optional[str]
    ) -> Dict[str, Any]:
        """Identifies regulatory bridge requirements, deficiency courses, or special eligibility."""
        rules = []
        status = "direct_entry"

        # Pre-Medical entering CS / AI / Computing
        if domain_id == "computer_science_it" and any(m in background for m in ["fsc_pre_med", "pre-medical", "biology", "bio"]):
            status = "bridge_required"
            rules.append({
                "rule_type": "HEC Deficiency Math Requirement",
                "authority": "Higher Education Commission (HEC) Pakistan",
                "description": "FSc Pre-Medical students are officially eligible for BS Computer Science, BS AI, and BS Software Engineering. "
                               "Students must pass two deficiency mathematics courses (6 credit hours total) during their first year of BS.",
                "action_items": [
                    "Study basic Algebra and Trigonometry prior to university entrance tests.",
                    "Register for Deficiency Math I in 1st Semester and Deficiency Math II in 2nd Semester."
                ]
            })

        # DAE entering Engineering or CS
        elif "dae" in background:
            status = "quota_bridge"
            rules.append({
                "rule_type": "DAE to Bachelor's Policy",
                "authority": "PEC / HEC",
                "description": "3-Year Diploma of Associate Engineering (DAE) holders can enter BSCS, BS-IT, and BE Engineering under reserved technology quota seats.",
                "action_items": [
                    "Check university-specific DAE quota seats (typically 2-5% of total intake).",
                    "Score high in mathematics and physics sections of university entrance tests."
                ]
            })

        # Pre-Engineering entering Medical
        elif domain_id == "medical_allied_health" and any(e in background for e in ["fsc_pre_eng", "pre-engineering", "math"]):
            status = "ineligible_or_additional_bio"
            rules.append({
                "rule_type": "PM&DC Mandatory Biology Requirement",
                "authority": "Pakistan Medical & Dental Council (PM&DC)",
                "description": "Admission into MBBS/BDS requires intermediate-level Biology. Pre-Engineering students must appear in Additional Biology through their respective BISE Board to become eligible for MDCAT.",
                "action_items": [
                    "Register for Additional Biology exam via BISE Intermediate Board.",
                    "Score >= 60% in intermediate science subjects and prepare for MDCAT."
                ]
            })

        # Humanities/Arts entering UI/UX or Business or Law
        elif domain_id in ["business_finance_commerce", "law_civil_services_social_sciences"] or sub_track_id == "ui_ux_design":
            status = "open_merit"
            rules.append({
                "rule_type": "Universal Eligibility",
                "authority": "HEC / Bar Council / ICAP",
                "description": "Students from ALL academic backgrounds (Science, Arts, Commerce) are 100% eligible for admission on open merit.",
                "action_items": [
                    "Focus on high GPA in your current stream.",
                    "Prepare for the relevant aptitude test (HEC LAT for Law, IBA/NUST test for Business)."
                ]
            })

        return {
            "status": status,
            "rules_count": len(rules),
            "rules": rules
        }


# Singleton instance for quick import
stage_roadmap_generator = StageRoadmapGenerator()

if __name__ == "__main__":
    gen = StageRoadmapGenerator()
    domains = gen.get_all_domains()
    print(f"Loaded {len(domains)} domains.")
    for d in domains:
        print(f" - {d['name']} ({len(d['sub_tracks'])} sub-tracks)")

    print("\nTesting personalized roadmap: FSc Pre-Med -> AI & Machine Learning:")
    res = gen.generate_personalized_roadmap(
        current_education_level="intermediate",
        academic_background="fsc_pre_med",
        ann_predicted_role="Software Engineer"
    )
    print("Target Role:", res["target_role"])
    print("Bridge Advisory Status:", res["bridge_advisory"]["status"])
    print("Sliced stages count:", len(res["sliced_progression"]))
    for st in res["sliced_progression"]:
        print(f"  * {st['stage_id']} (current: {st['is_current']}): {st['data']['title']}")
