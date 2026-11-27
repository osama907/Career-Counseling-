from fastapi.testclient import TestClient
from backend.app.main import app

def test_assessment_submission():
    client = TestClient(app)

    # 1. Register test user
    reg = client.post('/api/auth/register', json={
        'full_name': 'Test Student',
        'email': 'student_assessment_test@univ.edu',
        'password': 'password123'
    })
    assert reg.status_code == 200, reg.text
    token = reg.json()['access_token']
    headers = {'Authorization': f'Bearer {token}'}

    # 2. Submit assessment
    payload = {
        'profile': {
            'os_percentage': 82, 'algorithms_pct': 88, 'programming_pct': 90, 'se_pct': 85,
            'networks_pct': 79, 'electronics_pct': 74, 'architecture_pct': 78, 'mathematics_pct': 86,
            'communication_pct': 80, 'hours_per_day': 8, 'logical_quotient': 7, 'hackathons': 2,
            'coding_skills': 8, 'public_speaking': 6, 'can_work_long': 'yes', 'self_learning': 'yes',
            'extra_courses': 'yes', 'certifications': 'python', 'workshops': 'cloud computing',
            'talent_tests': 'yes', 'olympiads': 'no', 'reading_writing': 'excellent',
            'memory_capability': 'excellent', 'interested_subjects': 'programming',
            'job_or_studies': 'job', 'company_type': 'Product based', 'senior_inputs': 'yes',
            'interested_games': 'yes', 'book_type': 'Science', 'behaviour': 'gentle',
            'management_technical': 'Technical', 'salary_work': 'work', 'work_style': 'smart worker',
            'team_work': 'yes', 'introvert': 'no'
        }
    }

    res = client.post('/api/assessment/submit', json=payload, headers=headers)
    print('Assessment submit status:', res.status_code)
    assert res.status_code == 200, res.text
    data = res.json()
    print('Success! Top 5 Recommendations:')
    for rec in data['predictions']['predictions']:
        print(f"  Rank #{rec['rank']}: {rec['career']} ({rec['confidence']*100:.2f}%)")

if __name__ == '__main__':
    test_assessment_submission()

