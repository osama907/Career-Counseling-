"""
Generate Complete Career Knowledge Base for all 34 dataset classes.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(BASE_DIR, 'data', 'external', 'career_knowledge_base.json')
os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)

with open(os.path.join(BASE_DIR, 'reports', 'target_classes.json')) as f:
    classes = json.load(f)['classes']

templates = {
    'Developer': {
        'tech': ["Python", "Java", "C++", "Git", "REST APIs", "SQL", "Docker"],
        'soft': ["Problem Solving", "Collaboration", "Code Review", "Analytical Thinking"],
        'subj': ["Programming Concepts", "Data Structures", "Algorithms", "Software Engineering"],
        'certs': ["Oracle Java Certified", "AWS Developer Associate", "Azure Developer Associate"]
    },
    'Analyst': {
        'tech': ["SQL", "Python / R", "Power BI / Tableau", "Excel", "Data Modeling", "ETL"],
        'soft': ["Data Storytelling", "Critical Thinking", "Stakeholder Communication", "Business Acumen"],
        'subj': ["Mathematics", "Statistics", "Databases", "Communication Skills"],
        'certs': ["Power BI Data Analyst", "Tableau Certified Specialist", "Google Data Analytics"]
    },
    'Security': {
        'tech': ["Wireshark", "Firewalls / VPNs", "Linux", "SIEM (Splunk)", "Bash/Python", "Metasploit"],
        'soft': ["Threat Modeling", "Incident Response Under Pressure", "Integrity", "Attention to Detail"],
        'subj': ["Computer Networks", "Operating Systems", "Electronics", "Information Security"],
        'certs': ["CompTIA Security+", "CEH (Certified Ethical Hacker)", "CISSP", "Cisco CCNA Security"]
    },
    'Network': {
        'tech': ["TCP/IP, BGP, OSPF", "Cisco / Juniper CLI", "DNS/DHCP", "Network Monitoring", "Python Automation"],
        'soft': ["Troubleshooting", "Systematic Diagnosis", "Vendor Management", "Team Coordination"],
        'subj': ["Computer Networks", "Computer Architecture", "Electronics", "Operating Systems"],
        'certs': ["Cisco CCNA / CCNP", "CompTIA Network+", "AWS Advanced Networking"]
    },
    'Database': {
        'tech': ["PostgreSQL / MySQL", "Oracle DB", "MongoDB / Cassandra", "Database Tuning & Indexing", "Backup & Disaster Recovery"],
        'soft': ["High Reliability Focus", "Data Integrity Guarding", "Crisis Management"],
        'subj': ["Databases", "Operating Systems", "Computer Architecture", "Algorithms"],
        'certs': ["Oracle Database Administrator", "AWS Database Specialty", "Azure Database Administrator"]
    },
    'Design': {
        'tech': ["Figma", "Adobe XD", "User Research", "Wireframing & Prototyping", "Design Systems", "HTML/CSS basics"],
        'soft': ["Empathy", "Visual Communication", "User-Centric Design", "Feedback Acceptance"],
        'subj': ["Communication Skills", "Software Engineering", "Human-Computer Interaction"],
        'certs': ["Google UX Design Professional Certificate", "Nielsen Norman Group UX Master"]
    },
    'Management': {
        'tech': ["Jira / Confluence", "Agile & Scrum Frameworks", "Roadmapping", "Risk Management", "Budgeting"],
        'soft': ["Leadership", "Negotiation", "Conflict Resolution", "Strategic Planning"],
        'subj': ["Management", "Software Engineering", "Communication Skills"],
        'certs': ["PMP (Project Management Professional)", "Certified ScrumMaster (CSM)", "PRINCE2"]
    },
    'QA': {
        'tech': ["Selenium", "PyTest / JUnit", "Postman", "CI/CD Integration", "Performance Testing (JMeter)", "Bug Tracking"],
        'soft': ["Skepticism & Precision", "Root Cause Analysis", "Documentation Quality"],
        'subj': ["Software Engineering", "Programming Concepts", "Algorithms"],
        'certs': ["ISTQB Certified Tester", "Certified Software Quality Analyst (CSQA)"]
    },
    'Support': {
        'tech': ["Active Directory", "Helpdesk Ticketing (ServiceNow)", "Windows/Linux Troubleshooting", "Remote Access Tools"],
        'soft': ["Patience", "Empathy", "Clear Explanations", "Customer Service"],
        'subj': ["Operating Systems", "Computer Networks", "Communication Skills"],
        'certs': ["CompTIA A+", "Microsoft Modern Desktop Administrator", "ITIL Foundation"]
    }
}

kb = {}
for role in classes:
    role_lower = role.lower()
    if 'security' in role_lower or 'auditor' in role_lower:
        cat = 'Security'
    elif 'network' in role_lower:
        cat = 'Network'
    elif 'database' in role_lower or 'data architect' in role_lower:
        cat = 'Database'
    elif 'analyst' in role_lower or 'business' in role_lower or 'e-commerce' in role_lower or 'crm' in role_lower:
        cat = 'Analyst'
    elif 'ux' in role_lower or 'design' in role_lower:
        cat = 'Design'
    elif 'manager' in role_lower or 'project' in role_lower:
        cat = 'Management'
    elif 'quality' in role_lower or 'qa' in role_lower or 'testing' in role_lower:
        cat = 'QA'
    elif 'support' in role_lower or 'help desk' in role_lower:
        cat = 'Support'
    else:
        cat = 'Developer'

    t = templates[cat]

    kb[role] = {
        "title": role,
        "category": cat,
        "description": f"Professional specializing in {role.lower()} within modern technology organizations, balancing engineering principles, quality, and business requirements.",
        "responsibilities": [
            f"Execute core lifecycle activities aligned with {role}",
            "Collaborate with multi-disciplinary engineering and operations teams",
            "Maintain technical documentation and adhere to industry standards",
            "Participate in design, implementation, and review workflows"
        ],
        "technical_skills": t['tech'],
        "soft_skills": t['soft'],
        "relevant_academic_subjects": t['subj'],
        "certifications": t['certs'],
        "roadmap": {
            "beginner": [
                f"Master fundamental computing concepts and programming basics relevant to {role}",
                "Learn Git version control and collaborative workflows",
                "Complete introductory coursework in core subject areas"
            ],
            "intermediate": [
                f"Build 2-3 portfolio projects demonstrating practical {role} competencies",
                "Learn industry-standard tooling, frameworks, and testing methodologies",
                "Prepare for entry-level professional certification"
            ],
            "advanced": [
                f"Architect scalable, enterprise-grade solutions in the {role} domain",
                "Lead technical initiatives, conduct mentoring, and optimize system workflows",
                "Achieve advanced industry credentials and contribute to professional standards"
            ]
        },
        "projects": [
            f"End-to-End {role} Capstone System",
            "Open Source Contribution to Relevant Tooling",
            "Automated Testing & Monitoring Pipeline"
        ]
    }

with open(OUT_PATH, 'w', encoding='utf-8') as f:
    json.dump(kb, f, indent=2)

print(f"Generated comprehensive knowledge base for all {len(kb)} career categories.")

