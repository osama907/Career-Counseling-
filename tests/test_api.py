"""
API Unit & Integration Test Suite
Tests FastAPI endpoint functions and validation schemas.
"""

import os
import sys
import pytest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from backend.app.main import (
    health_check,
    get_all_careers,
    get_career_detail,
    register,
    login,
    RegisterRequest,
    LoginRequest,
    StudentProfileRequest,
    predict_careers
)


def test_health_check():
    data = health_check()
    assert data["status"] == "healthy"
    assert data["version"] == "1.0.0"
    assert data["model_ready"] is True


def test_career_endpoints():
    data = get_all_careers()
    assert data["total"] == 34
    assert len(data["careers"]) == 34

    # Test career detail for valid index
    detail = get_career_detail(0)
    assert detail["career_id"] == 0
    assert detail["name"] == "Applications Developer"
    assert "details" in detail

    # Test invalid index raises 404
    from fastapi import HTTPException
    with pytest.raises(HTTPException):
        get_career_detail(999)


def test_auth_workflow():
    unique_email = f"student_{os.getpid()}@university.edu"
    req = RegisterRequest(
        full_name="Academic Tester",
        email=unique_email,
        password="securepassword123",
        university="Faculty of Computing",
        year=4
    )
    res = register(req)
    assert "access_token" in res
    assert res["full_name"] == "Academic Tester"

    # Test login
    login_req = LoginRequest(
        email=unique_email,
        password="securepassword123"
    )
    login_res = login(login_req)
    assert "access_token" in login_res
    assert login_res["access_token"] == res["access_token"]


def test_prediction_direct():
    profile = StudentProfileRequest(
        os_percentage=85.0,
        algorithms_pct=90.0,
        programming_pct=92.0,
        se_pct=88.0,
        networks_pct=78.0,
        electronics_pct=70.0,
        architecture_pct=80.0,
        mathematics_pct=85.0,
        communication_pct=82.0,
        hours_per_day=8.0,
        logical_quotient=8,
        hackathons=3,
        coding_skills=9,
        public_speaking=7,
        can_work_long="yes",
        self_learning="yes",
        extra_courses="yes",
        certifications="python",
        workshops="cloud computing",
        talent_tests="yes",
        olympiads="no",
        reading_writing="excellent",
        memory_capability="excellent",
        interested_subjects="programming",
        job_or_studies="job",
        company_type="Product based",
        senior_inputs="yes",
        interested_games="yes",
        book_type="Science",
        behaviour="gentle",
        management_technical="Technical",
        salary_work="work",
        work_style="smart worker",
        team_work="yes",
        introvert="no"
    )

    preds = predict_careers(profile)
    assert len(preds) == 5
    assert preds[0]["rank"] == 1
    assert preds[0]["confidence"] > 0
    total_conf = sum(p["confidence"] for p in preds)
    assert 0 < total_conf <= 1.0


if __name__ == '__main__':
    test_health_check()
    test_career_endpoints()
    test_auth_workflow()
    test_prediction_direct()
    print("All direct API tests passed successfully!")
