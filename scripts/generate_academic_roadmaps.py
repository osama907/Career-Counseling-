"""
Script to generate data/external/academic_roadmaps.json
Covers 6 major domains, 8 CS sub-tracks, 4 progressive stages each, and 34 ANN role mappings.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(BASE_DIR, 'data', 'external', 'academic_roadmaps.json')

DATA = {
    "metadata": {
        "title": "Comprehensive Multi-Stage Academic & Career Roadmaps",
        "version": "2.0.0",
        "description": "4-stage progressive educational roadmaps (Matric -> Intermediate -> Bachelor's -> Post-Bachelor's) covering Computer Science specializations and all major academic domains.",
        "verified_authorities": [
            "HEC (Higher Education Commission Pakistan)",
            "roadmap.sh & ACM/IEEE Computing Curricula",
            "PEC (Pakistan Engineering Council - Washington Accord Level II)",
            "PM&DC (Pakistan Medical and Dental Council)",
            "ICAP (Institute of Chartered Accountants of Pakistan)",
            "PCATP (Pakistan Council of Architects and Town Planners)",
            "Pakistan Bar Council & FPSC (Federal Public Service Commission)"
        ]
    },
    "domains": [
        {
            "id": "computer_science_it",
            "name": "Computer Science & Information Technology",
            "icon": "💻",
            "description": "Computing, Software Engineering, Artificial Intelligence, and Digital Technologies.",
            "authority": "roadmap.sh, ACM, IEEE Computer Society, NCEAC (HEC)",
            "salary_range": "$60,000 - $150,000 / PKR 100k - 650k/month",
            "sub_tracks": [
                {
                    "id": "ai_ml",
                    "name": "Artificial Intelligence & Machine Learning",
                    "tagline": "Build intelligent systems, deep learning models, LLMs, and computer vision solutions.",
                    "stage_1_matric": {
                        "title": "Matric (Grades 9-10) - Mathematical & Algorithmic Foundation",
                        "recommended_streams": ["Matric Science (Computer Science)", "Matric Science (Biology - if switching with Math)"],
                        "key_subjects": ["Mathematics (Algebra, Geometry, Trigonometry)", "Computer Science (Basic Logic, C/Python intro)", "Physics"],
                        "entry_test_prep_foundation": "Develop strong mathematical problem-solving speed; practice Olympiad-style math puzzles.",
                        "early_habits": ["Daily 30-min coding on Scratch or Python via Replit", "Understanding variable assignment and conditional branching", "Typing speed > 40 WPM"],
                        "bridge_notes": "Aim for >80% overall in Matric to secure admission in top college ICS/Pre-Engineering programs."
                    },
                    "stage_2_intermediate": {
                        "title": "Intermediate (Grades 11-12) - Calculus & Programming Core",
                        "eligible_streams": ["ICS (Math, Physics/Stats, CS)", "FSc Pre-Engineering (Math, Physics, Chem)", "FSc Pre-Medical (Eligible via HEC Math Bridge)"],
                        "required_entry_tests": ["NUST NET (Computing)", "FAST-NU Entry Test", "GIKI Admission Test", "PUCIT / NTS NAT-ICS"],
                        "deficiency_rules": "HEC Policy: FSc Pre-Medical students can enroll in BS Artificial Intelligence / BSCS provided they clear two deficiency Mathematics courses (6 credit hours) during their first year.",
                        "core_focus_areas": ["Calculus & Analytical Geometry", "Matrices, Vectors & Linear Systems", "Probability & Statistics", "Python Programming basics"],
                        "foundational_projects": ["Student Grade Predictor using Scikit-Learn", "Rule-based Chatbot with Python regex", "Linear Regression Housing Price Estimator"]
                    },
                    "stage_3_bachelors": {
                        "title": "Bachelor's Degree (Years 1-4) - Deep Learning & Production ML",
                        "relevant_degrees": ["BS Artificial Intelligence (BSAI)", "BS Computer Science (BSCS)", "BS Data Science (BSDS)"],
                        "year_milestones": {
                            "year_1": "Master C++/Python, Object-Oriented Programming, Discrete Mathematics, and Multivariable Calculus.",
                            "year_2": "Data Structures & Algorithms (DSA), Linear Algebra, Probability & Statistics, Database Management Systems (SQL).",
                            "year_3": "Machine Learning (Supervised/Unsupervised), Deep Learning (PyTorch/TensorFlow), Computer Vision (OpenCV), NLP (Transformers, HuggingFace), Cloud ML basics.",
                            "year_4": "Final Year Project (FYP) focused on Generative AI/LLMs or Medical Imaging, Kaggle competitions, and MLOps (Docker, MLflow, FastAPI)."
                        },
                        "tech_stack_or_curriculum": ["Python", "PyTorch", "TensorFlow", "Scikit-Learn", "HuggingFace Transformers", "Docker", "FastAPI", "Pandas/NumPy", "MLflow"],
                        "internship_strategy": "Apply for AI Research or ML Engineering internships at technology incubators (NIC) or software export houses in Summer after Year 3.",
                        "fyp_guidance": "Choose an impactful real-world problem: e.g., Automated Diagnostic Screening from X-Rays, Urdu Speech-to-Text LLM, or Precision Agriculture Drone AI."
                    },
                    "stage_4_post_bachelors": {
                        "title": "Post-Bachelor's & Career Advancement - Research & Enterprise AI",
                        "entry_roles": ["Junior ML Engineer", "AI Associate", "Data Scientist", "NLP Developer"],
                        "mid_senior_ladder": ["Senior Machine Learning Engineer", "Lead AI Architect", "Director of AI Research / Head of Data"],
                        "certifications": ["AWS Certified Machine Learning - Specialty", "Google Cloud Professional ML Engineer", "TensorFlow Developer Certificate"],
                        "higher_education": ["MS in Artificial Intelligence / Robotics", "PhD in Computer Vision or Natural Language Processing (Fulbright / Erasmus Mundus)"],
                        "entrepreneurship_freelancing": ["Build AI SaaS micro-tools (wrapping specialized LLM workflows)", "Freelancing on Upwork/Toptan in PyTorch pipeline automation"]
                    }
                },
                {
                    "id": "fullstack_web",
                    "name": "Full-Stack Web Development",
                    "tagline": "Engineer end-to-end web applications, reactive frontends, and scalable cloud microservices.",
                    "stage_1_matric": {
                        "title": "Matric (Grades 9-10) - Web Basics & Logic",
                        "recommended_streams": ["Matric Science (Computer Science)", "Matric General with Computer"],
                        "key_subjects": ["Computer Science (HTML basics)", "Mathematics", "English Comprehension"],
                        "entry_test_prep_foundation": "Build familiarity with HTML/CSS tags and web browsing architecture.",
                        "early_habits": ["Build a personal profile webpage with raw HTML and CSS", "Inspect element in browser to see how websites are styled", "Create a GitHub account"],
                        "bridge_notes": "Matric with Computer Science gives an immediate head start in syntax understanding."
                    },
                    "stage_2_intermediate": {
                        "title": "Intermediate (Grades 11-12) - JavaScript & Responsive Web",
                        "eligible_streams": ["ICS (Math, CS, Stats/Physics)", "FSc Pre-Engineering", "FSc Pre-Medical (Bridge math)", "I.Com (with IT)"],
                        "required_entry_tests": ["FAST-NU", "NUST NET", "COMSATS NTS-NAT", "PUCIT / ITU Admission Test"],
                        "deficiency_rules": "Students from all academic streams can enter BS Software Engineering or BS Computer Science provided intermediate marks exceed 50% and math deficiency courses are completed if non-math background.",
                        "core_focus_areas": ["Modern JavaScript (ES6+, async/await)", "CSS Frameworks (Tailwind CSS)", "Basic Git version control", "HTTP requests & JSON APIs"],
                        "foundational_projects": ["Responsive Portfolio Website", "Interactive To-Do App with LocalStorage", "Weather App fetching open REST APIs"]
                    },
                    "stage_3_bachelors": {
                        "title": "Bachelor's Degree (Years 1-4) - Full-Stack Engineering & Microservices",
                        "relevant_degrees": ["BS Software Engineering (BSSE)", "BS Computer Science (BSCS)", "BS Information Technology (BSIT)"],
                        "year_milestones": {
                            "year_1": "C++ fundamentals, Git/GitHub, HTML5/CSS3, JavaScript (DOM, Events), Discrete Structures.",
                            "year_2": "React.js / Next.js, Node.js / Express or Python FastAPI, SQL Databases (PostgreSQL) and NoSQL (MongoDB), DSA.",
                            "year_3": "State management (Redux/Zustand), Docker containerization, REST & GraphQL APIs, CI/CD with GitHub Actions, Cloud deployment (AWS/Vercel).",
                            "year_4": "Final Year Project (Enterprise Full-Stack Platform), System Design & Scalability, Microservices architecture, Redis caching, production security."
                        },
                        "tech_stack_or_curriculum": ["TypeScript", "React / Next.js", "Node.js / Express", "FastAPI / Django", "PostgreSQL", "Docker", "Tailwind CSS", "Redis"],
                        "internship_strategy": "Contribute to open-source software on GitHub; secure a Summer Internship in Web Engineering after 6th semester.",
                        "fyp_guidance": "Build a production-grade multi-tenant SaaS application, e.g., Telemedicine Consultation Platform with WebRTC, or School ERP with Stripe/PayFast."
                    },
                    "stage_4_post_bachelors": {
                        "title": "Post-Bachelor's & Career Advancement - Senior Engineering & Architecture",
                        "entry_roles": ["Junior Full-Stack Developer", "Frontend Engineer (React)", "Backend Engineer (Node/Python)"],
                        "mid_senior_ladder": ["Senior Full-Stack Engineer", "Staff Software Engineer", "Principal Software Architect", "VP of Engineering / CTO"],
                        "certifications": ["AWS Certified Solutions Architect - Associate", "Meta Front-End / Back-End Professional Certificate", "CKAD (Kubernetes App Developer)"],
                        "higher_education": ["MS in Software Engineering (Advanced Distributed Systems)", "MBA in Technology Management"],
                        "entrepreneurship_freelancing": ["Remote full-time roles via Turing, Arc, or Remotive ($3,000 - $8,000/mo)", "Launch a niche SaaS product"]
                    }
                },
                {
                    "id": "mobile_app",
                    "name": "Mobile Application Development",
                    "tagline": "Craft native and cross-platform mobile apps for iOS and Android.",
                    "stage_1_matric": {
                        "title": "Matric (Grades 9-10) - UI Intuition & Mobile Logic",
                        "recommended_streams": ["Matric Science (Computer Science)"],
                        "key_subjects": ["Computer Science", "Mathematics", "English"],
                        "entry_test_prep_foundation": "Understand mobile OS concepts (Android, iOS) and app store ecosystems.",
                        "early_habits": ["Experiment with MIT App Inventor or Kodular to understand event-driven blocks", "Test open-source Android apps"],
                        "bridge_notes": "A simple laptop with 8GB RAM is adequate to start Flutter/Dart basics."
                    },
                    "stage_2_intermediate": {
                        "title": "Intermediate (Grades 11-12) - Dart & Object-Oriented Logic",
                        "eligible_streams": ["ICS (Math, CS)", "FSc Pre-Engineering", "FSc Pre-Medical"],
                        "required_entry_tests": ["FAST-NU", "NUST NET", "COMSATS NTS-NAT", "PUCIT"],
                        "deficiency_rules": "All intermediate students are eligible for BS Computer Science/Software Engineering with standard HEC bridge guidelines.",
                        "core_focus_areas": ["Object-Oriented Programming (Classes, Inheritance, Polymorphism)", "Dart programming language basics", "Mobile UI widgets"],
                        "foundational_projects": ["Habit Tracker App with Flutter", "Expense Calculator with Local Storage", "Quiz App with Timer and Scoreboard"]
                    },
                    "stage_3_bachelors": {
                        "title": "Bachelor's Degree (Years 1-4) - Native & Cross-Platform Mastery",
                        "relevant_degrees": ["BS Computer Science (BSCS)", "BS Software Engineering (BSSE)"],
                        "year_milestones": {
                            "year_1": "Core C++/Java, OOP, basic app layouts.",
                            "year_2": "Flutter / React Native, State Management (Bloc / Riverpod / Redux), REST API integration, Firebase Auth.",
                            "year_3": "Native Android (Kotlin) / iOS (Swift) fundamentals, Offline sync (SQLite/Hive), Push notifications, In-app purchases.",
                            "year_4": "Publish 2+ apps on Google Play Store and Apple App Store, CI/CD with Fastlane, FYP mobile-first platform."
                        },
                        "tech_stack_or_curriculum": ["Flutter", "Dart", "Kotlin", "Swift", "React Native", "Firebase", "SQLite/Room", "REST/GraphQL"],
                        "internship_strategy": "Build a live Play Store portfolio app to show working APKs directly to tech interviewers.",
                        "fyp_guidance": "Real-time emergency dispatch app with GPS tracking, or AI-powered nutrition scanner app utilizing camera and on-device TFLite."
                    },
                    "stage_4_post_bachelors": {
                        "title": "Post-Bachelor's & Career Advancement - Mobile Tech Leadership",
                        "entry_roles": ["Junior Flutter Developer", "Android Developer (Kotlin)", "iOS Developer (Swift)"],
                        "mid_senior_ladder": ["Senior Mobile Developer", "Mobile Tech Lead", "Director of Mobile Products"],
                        "certifications": ["Google Associate Android Developer", "Meta React Native Specialization"],
                        "higher_education": ["MS in Human-Computer Interaction (HCI) or Computer Science"],
                        "entrepreneurship_freelancing": ["Build commercial mobile apps for international clients on Upwork ($40-$80/hr)", "Subscription-based consumer utility apps"]
                    }
                },
                {
                    "id": "data_science",
                    "name": "Data Science & Business Analytics",
                    "tagline": "Turn massive structured and unstructured data into strategic predictive insights.",
                    "stage_1_matric": {
                        "title": "Matric (Grades 9-10) - Numerical Analysis & Statistics",
                        "recommended_streams": ["Matric Science (Computer)", "Matric Science (Bio)"],
                        "key_subjects": ["Mathematics (Statistics, Mean, Median, Graphs)", "Computer Science"],
                        "entry_test_prep_foundation": "Focus on data interpretation from charts, tables, and algebraic formulas.",
                        "early_habits": ["Practice Excel/Google Sheets formulas (SUM, AVERAGE, VLOOKUP, Pivot Tables)", "Read tech articles on how Spotify and Netflix use data"],
                        "bridge_notes": "Analytical curiosity and attention to detail are core strengths for data science."
                    },
                    "stage_2_intermediate": {
                        "title": "Intermediate (Grades 11-12) - Probability & Python Fundamentals",
                        "eligible_streams": ["ICS (Statistics/Math/CS)", "FSc Pre-Engineering", "I.Com (with Math)", "FSc Pre-Medical"],
                        "required_entry_tests": ["FAST-NU (Data Science Test)", "NUST NET", "ITU Admission Test", "COMSATS NTS-NAT"],
                        "deficiency_rules": "Students with intermediate Statistics or Mathematics have seamless admission into BS Data Science.",
                        "core_focus_areas": ["Probability distributions & Hypothesis Testing", "Python for Data Analysis (Pandas, Matplotlib)", "SQL database queries"],
                        "foundational_projects": ["COVID-19 or World Cup Data Dashboard in Excel/Python", "Exploratory Data Analysis (EDA) on Titanic dataset using Pandas", "Interactive Power BI Sales Report"]
                    },
                    "stage_3_bachelors": {
                        "title": "Bachelor's Degree (Years 1-4) - Statistical Modeling & Big Data",
                        "relevant_degrees": ["BS Data Science (BSDS)", "BS Computer Science (BSCS)", "BS Artificial Intelligence (BSAI)"],
                        "year_milestones": {
                            "year_1": "Python programming, Calculus, Linear Algebra, Business Communications.",
                            "year_2": "DSA, Advanced SQL, Multivariate Probability, EDA with Seaborn/Plotly, Data Wrangling.",
                            "year_3": "Machine Learning algorithms (Regression, Random Forest, XGBoost), Big Data tools (Apache Spark), Business Intelligence (Power BI/Tableau).",
                            "year_4": "Time-Series Forecasting, A/B Testing methodologies, Cloud Data Warehouses (Snowflake/BigQuery), FYP in predictive analytics."
                        },
                        "tech_stack_or_curriculum": ["Python", "SQL", "Pandas", "NumPy", "Scikit-Learn", "Power BI / Tableau", "Apache Spark", "Snowflake / BigQuery"],
                        "internship_strategy": "Intern with banking, telecom (Jazz, Telenor), or e-commerce (Daraz) data intelligence teams.",
                        "fyp_guidance": "Customer Churn & Lifetime Value Prediction for Telecom, or Algorithmic Stock Sentiment Analysis using Twitter/Reddit streams."
                    },
                    "stage_4_post_bachelors": {
                        "title": "Post-Bachelor's & Career Advancement - Strategic Data Leadership",
                        "entry_roles": ["Data Analyst", "Junior Data Scientist", "BI Developer", "Data Engineer"],
                        "mid_senior_ladder": ["Senior Data Scientist", "Lead Data Analyst", "Head of Analytics / Chief Data Officer (CDO)"],
                        "certifications": ["IBM Data Science Professional", "Microsoft Certified: Power BI Data Analyst Associate", "Google Data Analytics Professional"],
                        "higher_education": ["MS in Data Science / Business Analytics", "PhD in Quantitative Statistics / Machine Learning"],
                        "entrepreneurship_freelancing": ["Consulting for global SMEs in marketing analytics and customer retention", "Data pipeline automation contracts"]
                    }
                },
                {
                    "id": "cybersecurity",
                    "name": "Cybersecurity & Ethical Hacking",
                    "tagline": "Protect digital infrastructure, conduct penetration testing, and defend against cyber warfare.",
                    "stage_1_matric": {
                        "title": "Matric (Grades 9-10) - Operating Systems & Networking Foundations",
                        "recommended_streams": ["Matric Science (Computer Science)"],
                        "key_subjects": ["Computer Science (Networking, Binary math)", "Mathematics", "Physics"],
                        "entry_test_prep_foundation": "Understand IP addresses, DNS, and fundamental internet safety.",
                        "early_habits": ["Install Linux (Ubuntu/Kali) on a virtual machine (VirtualBox)", "Learn basic bash commands (ls, cd, grep, chmod, ifconfig)", "Play beginner CTF challenges (OverTheWire Bandit)"],
                        "bridge_notes": "Ethics is paramount: only practice security tools on systems you own or authorized labs."
                    },
                    "stage_2_intermediate": {
                        "title": "Intermediate (Grades 11-12) - Network Protocols & Scripting",
                        "eligible_streams": ["ICS (Math, Physics, CS)", "FSc Pre-Engineering", "FSc Pre-Medical"],
                        "required_entry_tests": ["Air University Entry Test (Cybersecurity Center)", "NUST NET", "FAST-NU", "Bahria / COMSATS NTS"],
                        "deficiency_rules": "Intermediate students from ICS and Pre-Engineering are ideally primed for BS Cybersecurity.",
                        "core_focus_areas": ["OSI 7-Layer Model & TCP/IP handshake", "Subnetting and packet inspection with Wireshark", "Python automation scripting"],
                        "foundational_projects": ["Simple Port Scanner in Python", "Network Packet Sniffer and Protocol Analyzer", "OverTheWire Bandit completion (Levels 1-25)"]
                    },
                    "stage_3_bachelors": {
                        "title": "Bachelor's Degree (Years 1-4) - Penetration Testing & Defense Ops",
                        "relevant_degrees": ["BS Cybersecurity (BSCyS)", "BS Computer Science (BSCS)", "BS Information Security"],
                        "year_milestones": {
                            "year_1": "C/C++ systems programming, Computer Organization, Discrete Math, Linux Administration.",
                            "year_2": "Computer Networks, Cryptography (Symmetric, Asymmetric, Hashing), Operating System Internals, Python for Security.",
                            "year_3": "Web Application Penetration Testing (OWASP Top 10), Network Security, Digital Forensics, SIEM tools (Splunk, Wazuh).",
                            "year_4": "Reverse Engineering, Malware Analysis, Cloud Security (AWS/Azure IAM), FYP Security Tooling, HackTheBox/TryHackMe rank."
                        },
                        "tech_stack_or_curriculum": ["Linux (Kali/Debian)", "Wireshark", "Burp Suite", "Metasploit", "Python/Bash", "Splunk", "Nmap", "Docker"],
                        "internship_strategy": "Intern at Security Operations Centers (SOC) in banks, telecommunications, or MSSP firms.",
                        "fyp_guidance": "Automated Vulnerability Scanner for Smart Contracts, or AI-powered Intrusion Detection System (IDS) analyzing anomalous network telemetry."
                    },
                    "stage_4_post_bachelors": {
                        "title": "Post-Bachelor's & Career Advancement - Elite Red/Blue Teaming & CISO",
                        "entry_roles": ["SOC Analyst (Tier 1/2)", "Junior Penetration Tester", "Cybersecurity Specialist", "Information Security Officer"],
                        "mid_senior_ladder": ["Senior Penetration Tester", "Red Team Lead", "Incident Response Manager", "Chief Information Security Officer (CISO)"],
                        "certifications": ["CompTIA Security+", "Certified Ethical Hacker (CEH)", "Offensive Security Certified Professional (OSCP)", "CISSP"],
                        "higher_education": ["MS in Information Security / Cyber Forensics", "Executive Security Leadership Diplomas"],
                        "entrepreneurship_freelancing": ["Bug Bounty hunting on HackerOne and Bugcrowd (bounties up to $10,000+ per vulnerability)", "Cyber audit firm"]
                    }
                },
                {
                    "id": "cloud_devops",
                    "name": "Cloud Computing & DevOps",
                    "tagline": "Automate cloud infrastructure, orchestrate containers, and power global-scale CI/CD pipelines.",
                    "stage_1_matric": {
                        "title": "Matric (Grades 9-10) - System Concepts & Server Basics",
                        "recommended_streams": ["Matric Science (Computer Science)"],
                        "key_subjects": ["Computer Science", "Mathematics", "English"],
                        "entry_test_prep_foundation": "Understand client-server architecture and how websites stay online 24/7.",
                        "early_habits": ["Deploy a simple static website on GitHub Pages or Netlify for free", "Understand cloud storage concepts (Google Drive vs S3)"],
                        "bridge_notes": "High curiosity about how systems run at massive scale is the best foundation for Cloud."
                    },
                    "stage_2_intermediate": {
                        "title": "Intermediate (Grades 11-12) - Linux CLI & Automation",
                        "eligible_streams": ["ICS (Math, CS)", "FSc Pre-Engineering", "DAE (IT/Electronics)"],
                        "required_entry_tests": ["NUST NET", "FAST-NU", "COMSATS", "NTS-NAT"],
                        "deficiency_rules": "DAE in Computer or IT Technology can get direct admission into BSCS/BS-IT under technology quota.",
                        "core_focus_areas": ["Linux command line and permissions", "Basic Shell scripting (Bash)", "Git workflow (branching, pull requests)"],
                        "foundational_projects": ["Automated backup script using Bash and cron jobs", "Multi-page website hosted on AWS S3 with CloudFront", "Basic Docker container running a Python web server"]
                    },
                    "stage_3_bachelors": {
                        "title": "Bachelor's Degree (Years 1-4) - Infrastructure as Code & Kubernetes",
                        "relevant_degrees": ["BS Computer Science (BSCS)", "BS Software Engineering (BSSE)", "BS Information Technology (BSIT)"],
                        "year_milestones": {
                            "year_1": "Programming Fundamentals (C++/Python), Operating Systems, Computer Networks.",
                            "year_2": "Linux System Administration, Docker containerization, Git version control, Database management.",
                            "year_3": "Cloud Computing (AWS/Azure Core Services), CI/CD pipelines (GitHub Actions, GitLab CI), Infrastructure as Code (Terraform).",
                            "year_4": "Kubernetes orchestration (K8s), Monitoring & Observability (Prometheus, Grafana), SRE principles, Cloud Cost Optimization FYP."
                        },
                        "tech_stack_or_curriculum": ["AWS / GCP / Azure", "Docker", "Kubernetes", "Terraform", "GitHub Actions", "Prometheus & Grafana", "Linux", "Python/Go"],
                        "internship_strategy": "Intern as a Cloud Intern or Site Reliability Engineer (SRE) trainee at tech companies running high-traffic platforms.",
                        "fyp_guidance": "High-Availability Multi-Region Microservices Infrastructure with Auto-Healing and Zero-Downtime Deployment Canary pipelines."
                    },
                    "stage_4_post_bachelors": {
                        "title": "Post-Bachelor's & Career Advancement - SRE & Enterprise Cloud Architect",
                        "entry_roles": ["DevOps Engineer", "Cloud Support Associate", "Site Reliability Engineer (SRE)", "Infrastructure Automation Specialist"],
                        "mid_senior_ladder": ["Senior DevOps Engineer", "Lead Cloud Architect", "Director of Infrastructure / Head of Platform Engineering"],
                        "certifications": ["AWS Certified Solutions Architect", "Certified Kubernetes Administrator (CKA)", "HashiCorp Certified: Terraform Associate"],
                        "higher_education": ["MS in Cloud Computing / Distributed Systems", "Executive Master's in IT Management"],
                        "entrepreneurship_freelancing": ["Remote DevOps consulting ($80 - $150/hr)", "Cloud migration contracts for legacy enterprise businesses"]
                    }
                },
                {
                    "id": "game_dev",
                    "name": "Game Development & Interactive Media",
                    "tagline": "Design immersive 3D/2D games, physics engines, AR/VR experiences, and interactive virtual worlds.",
                    "stage_1_matric": {
                        "title": "Matric (Grades 9-10) - Creative Geometry & Game Physics",
                        "recommended_streams": ["Matric Science (Computer)", "Matric Arts with Computer"],
                        "key_subjects": ["Mathematics (Vectors, Coordinate Geometry, Angles)", "Computer Science", "Physics (Mechanics, Gravity)"],
                        "entry_test_prep_foundation": "Study mathematical vectors and physical kinematics.",
                        "early_habits": ["Build simple 2D games on Scratch or Construct 3 without code", "Study how game levels guide player intuition"],
                        "bridge_notes": "Blends creative storytelling and visual art with rigorous mathematical coding."
                    },
                    "stage_2_intermediate": {
                        "title": "Intermediate (Grades 11-12) - C# Fundamentals & Unity Engine",
                        "eligible_streams": ["ICS (Math, CS)", "FSc Pre-Engineering", "FA with IT"],
                        "required_entry_tests": ["ITU Game Design / CS Test", "NUST NET", "FAST-NU", "COMSATS"],
                        "deficiency_rules": "All intermediate students can enter BS Game Development or BSCS with standard math requirements.",
                        "core_focus_areas": ["C# Programming fundamentals", "Unity 3D Engine interface and prefabs", "Basic 3D modeling in Blender"],
                        "foundational_projects": ["2D Endless Runner game in Unity", "3D Roll-a-Ball obstacle course with physics", "Text adventure game with branching narratives in C#"]
                    },
                    "stage_3_bachelors": {
                        "title": "Bachelor's Degree (Years 1-4) - Unreal Engine & Multiplayer Networking",
                        "relevant_degrees": ["BS Game Development", "BS Computer Science (BSCS)", "BS Software Engineering (BSSE)"],
                        "year_milestones": {
                            "year_1": "C++ fundamentals, Linear Algebra, Game Mathematics, OOP.",
                            "year_2": "Data Structures, Unity 3D, C# scripting, 3D Vector Math, Shader programming basics.",
                            "year_3": "Unreal Engine 5 (C++ and Blueprints), Multiplayer Networking (Photon/WebSockets), Game AI (State Machines, Pathfinding A*), Sound integration.",
                            "year_4": "Complete commercial game capstone (itch.io / Steam demo release), Optimization for mobile/PC, VR/AR integration."
                        },
                        "tech_stack_or_curriculum": ["Unity (C#)", "Unreal Engine 5 (C++)", "Blender (3D Modeling)", "OpenGL / DirectX basics", "Git for Games (LFS)", "Photon Multiplayer"],
                        "internship_strategy": "Join game studios in Lahore, Islamabad, or Karachi; publish games to game jams (Global Game Jam, Ludum Dare).",
                        "fyp_guidance": "Produce a playable Steam-ready Indie Game demo featuring unique multiplayer mechanics or procedurally generated worlds."
                    },
                    "stage_4_post_bachelors": {
                        "title": "Post-Bachelor's & Career Advancement - AAA Studios & Game Leadership",
                        "entry_roles": ["Junior Gameplay Programmer", "Unity Developer", "Technical Artist", "Level Designer"],
                        "mid_senior_ladder": ["Senior Gameplay Engineer", "Lead Game Architect", "Game Producer / Creative Director"],
                        "certifications": ["Unity Certified Professional: Programmer", "Unreal Engine Certified Creator"],
                        "higher_education": ["MS in Interactive Media / Game Technology (Europe/USA)", "Master in Computer Graphics"],
                        "entrepreneurship_freelancing": ["Launch an indie game studio; release mobile games with AdMob and In-App Purchases", "Contract 3D/VR modeling on Sketchfab"]
                    }
                },
                {
                    "id": "ui_ux_design",
                    "name": "UI/UX Design & Product Experience",
                    "tagline": "Design intuitive user journeys, wireframes, design systems, and delightful digital products.",
                    "stage_1_matric": {
                        "title": "Matric (Grades 9-10) - Visual Aesthetics & Empathy",
                        "recommended_streams": ["Matric Arts / General with Computer", "Matric Science"],
                        "key_subjects": ["Art & Design / Drawing", "Computer Science", "English Comprehension"],
                        "entry_test_prep_foundation": "Develop visual observation skills and critical analysis of everyday apps.",
                        "early_habits": ["Install Figma (free account) and learn vector shapes, pen tool, and colors", "Redesign a screen of your favorite mobile app on paper"],
                        "bridge_notes": "UI/UX does not require heavy calculus; human empathy, psychology, and design taste are key."
                    },
                    "stage_2_intermediate": {
                        "title": "Intermediate (Grades 11-12) - Wireframing & Design Systems",
                        "eligible_streams": ["FA (Fine Arts / Humanities)", "ICS", "I.Com", "FSc Pre-Medical / Pre-Engineering"],
                        "required_entry_tests": ["NCA Entrance Test & Portfolio", "NUST SADA Admission Test", "FAST-NU / ITU Design Test"],
                        "deficiency_rules": "Students from ANY intermediate background (Arts, Science, Commerce) are 100% eligible for BS UI/UX or BS Digital Media Design.",
                        "core_focus_areas": ["Color theory, typography, spacing, and contrast", "Figma auto-layout, components, and interactive prototypes", "User interview techniques"],
                        "foundational_projects": ["Figma redesign of a food delivery mobile app", "Case study analyzing why WhatsApp is easy to use for elderly users", "Personal portfolio website design in Figma"]
                    },
                    "stage_3_bachelors": {
                        "title": "Bachelor's Degree (Years 1-4) - Product Design & UX Research",
                        "relevant_degrees": ["BS Product Design", "BS Human-Computer Interaction", "BS Computer Science (with UI/UX focus)", "BFA Communication Design"],
                        "year_milestones": {
                            "year_1": "Design Fundamentals, Drawing, Color Theory, History of Design, Introduction to Web Design (HTML/CSS).",
                            "year_2": "User Research methodologies, Information Architecture, Wireframing, Figma Design Systems, Usability testing.",
                            "year_3": "Micro-interactions, Advanced prototyping, Design Tokens, Mobile App UX patterns, Working closely with frontend engineers.",
                            "year_4": "Publish 3 comprehensive UX Case Studies on Behance and Medium; complete an industry-partnered capstone product redesign."
                        },
                        "tech_stack_or_curriculum": ["Figma", "FigJam", "Adobe Creative Suite (Photoshop/Illustrator)", "Miro", "HTML5 & CSS3 basics", "Hotjar / Google Analytics", "UsabilityHub"],
                        "internship_strategy": "Intern at software export houses, creative agencies, or VC-backed tech startups as a Product Design Intern.",
                        "fyp_guidance": "Complete end-to-end UX overhaul of a public civic service (e.g. Railway Booking app or Passport Online portal) with documented user testing metrics."
                    },
                    "stage_4_post_bachelors": {
                        "title": "Post-Bachelor's & Career Advancement - Lead Product Designer & VP of Design",
                        "entry_roles": ["Junior UI/UX Designer", "Product Design Associate", "UX Researcher", "Visual Designer"],
                        "mid_senior_ladder": ["Senior Product Designer", "Lead UX Researcher", "Head of Design / VP of User Experience"],
                        "certifications": ["Google UX Design Professional Certificate", "Nielsen Norman Group (NN/g) UX Certification", "Interaction Design Foundation (IxDF) Master Classes"],
                        "higher_education": ["MS in Human-Computer Interaction (HCI)", "Master in Design Strategy (MDes)"],
                        "entrepreneurship_freelancing": ["Remote UI/UX consulting on Dribbble/Bribbble and Upwork ($50 - $120/hr)", "Build and sell premium Figma UI kits"]
                    }
                }
            ]
        },
        {
            "id": "medical_allied_health",
            "name": "Medical & Allied Health Sciences",
            "icon": "🩺",
            "description": "Medicine, Dentistry, Pharmacy, Physical Therapy, Nursing, and Biotech research.",
            "authority": "PM&DC (Pakistan Medical & Dental Council), CPSP (FCPS), Pharmacy Council",
            "salary_range": "$70,000 - $190,000 / PKR 90k - 550k/month",
            "stage_1_matric": {
                "title": "Matric (Grades 9-10) - Biological Sciences Foundation",
                "recommended_streams": ["Matric Science (Biology, Chemistry, Physics)"],
                "key_subjects": ["Biology (Cell biology, Physiology)", "Chemistry (Organic, Inorganic basics)", "Physics", "English"],
                "entry_test_prep_foundation": "Maintain rigorous academic consistency; target >85% marks to qualify for elite pre-medical college admissions.",
                "early_habits": ["Make colorful anatomical and biological diagrams from memory", "Read medical news and health science journals", "Develop disciplined 3-4 hours daily self-study"],
                "bridge_notes": "Matric with Biology is mandatory to enter FSc Pre-Medical in Pakistan."
            },
            "stage_2_intermediate": {
                "title": "Intermediate (Grades 11-12) - FSc Pre-Medical & MDCAT Preparation",
                "eligible_streams": ["FSc Pre-Medical (Biology, Chemistry, Physics)"],
                "required_entry_tests": ["MDCAT (National Medical & Dental College Admission Test)", "NUMS Entry Test (Armed Forces Institutes)", "AKU Admission Test (Aga Khan University)"],
                "deficiency_rules": "MDCAT syllabus strictly follows intermediate biology, chemistry, and physics. A minimum of 60% in FSc Pre-Medical is required to sit for MDCAT.",
                "core_focus_areas": ["Human Anatomy & Physiology, Genetics, Evolution", "Organic Chemistry reaction mechanisms & stoichiometry", "Electromagnetism, Modern Physics, and Optics"],
                "foundational_projects": ["First Aid and CPR volunteer training certification", "Local hospital or clinic observer shadowing experience"]
            },
            "stage_3_bachelors": {
                "title": "Bachelor's / Professional Degree (Years 1-5) - Clinical Rotations & Lab Sciences",
                "relevant_degrees": ["MBBS (5 Years - Medicine & Surgery)", "BDS (4 Years - Dental Surgery)", "Pharm-D (5 Years - Pharmacy)", "DPT (5 Years - Doctor of Physical Therapy)", "BS Nursing (4 Years)", "BS Biotechnology / Bioinformatics (4 Years)"],
                "year_milestones": {
                    "year_1": "Gross Anatomy, Histology, Medical Biochemistry, General Physiology.",
                    "year_2": "Neuroanatomy, Head & Neck, Systemic Physiology, Biochemical pathways, Professional ethics.",
                    "year_3": "General Pathology, Microbiology, Pharmacology, Forensic Medicine, early hospital ward visits.",
                    "year_4": "Special Pathology, Community Medicine, Ophthalmology (Eye), ENT (Ear, Nose, Throat).",
                    "year_5": "Internal Medicine, General Surgery, Obstetrics & Gynecology, Pediatrics, Intensive Care ward rotations."
                },
                "tech_stack_or_curriculum": ["Clinical Diagnostics", "Patient History Taking", "Surgical instruments", "Pharmacokinetics", "PCR & Genetic Sequencing (Biotech)", "Biostatistics"],
                "internship_strategy": "Mandatory 1-Year Paid House Job in teaching hospitals accredited by PM&DC directly following graduation.",
                "fyp_guidance": "Clinical epidemiological research paper on local public health challenges (e.g., Hepatitis prevalence or antibiotic resistance patterns)."
            },
            "stage_4_post_bachelors": {
                "title": "Post-Bachelor's & Career Advancement - Specialization & Fellowship",
                "entry_roles": ["Medical Officer (MO)", "House Officer", "Hospital Pharmacist", "Physical Therapist", "Biotech Research Assistant"],
                "mid_senior_ladder": ["Registrar / Senior Registrar", "Consultant Specialist (FCPS/MRCP/USMLE)", "Professor of Medicine / Head of Clinical Department"],
                "certifications": ["FCPS (Fellow of College of Physicians and Surgeons Pakistan)", "USMLE (United States Medical Licensing Exam - Steps 1, 2, 3)", "PLAB / UKMLA (United Kingdom)", "MRCP / MRCS (Royal College UK)"],
                "higher_education": ["FCPS / MS / MD Residency Specialization (4-5 Years)", "MPhil / PhD in Molecular Medicine or Public Health (MPH)"],
                "entrepreneurship_freelancing": ["Private Clinical Practice / Polyclinic", "Diagnostics & Pathology Lab Center franchise", "Healthcare tele-consultation platform"]
            }
        },
        {
            "id": "engineering_architecture",
            "name": "Engineering & Architecture",
            "icon": "⚙️",
            "description": "Core engineering disciplines (Electrical, Mechanical, Civil, Mechatronics) and Architecture.",
            "authority": "PEC (Pakistan Engineering Council - Washington Accord Level II), PCATP",
            "salary_range": "$55,000 - $130,000 / PKR 80k - 450k/month",
            "stage_1_matric": {
                "title": "Matric (Grades 9-10) - Physics & Spatial Mathematics",
                "recommended_streams": ["Matric Science (Physics, Chemistry, Math)"],
                "key_subjects": ["Mathematics (Algebra, Geometry, Trigonometry)", "Physics (Forces, Electricity, Pressure)", "Chemistry"],
                "entry_test_prep_foundation": "Focus on numerical calculation speed without calculator; understand real-world physics laws.",
                "early_habits": ["Build simple mechanical mechanisms or electronic circuits with batteries and LEDs", "Practice 2D/3D technical drawing"],
                "bridge_notes": "A minimum of 70% in Matric is typically needed for merit-based FSc Pre-Engineering admission."
            },
            "stage_2_intermediate": {
                "title": "Intermediate (Grades 11-12) - FSc Pre-Engineering & Technical Tests",
                "eligible_streams": ["FSc Pre-Engineering (Math, Physics, Chemistry)", "ICS with Physics", "DAE (3-Year Diploma of Associate Engineering)"],
                "required_entry_tests": ["ECAT (UET Punjab)", "NUST NET (Engineering)", "GIKI Engineering Entrance Test", "PIEAS Admission Test", "NEDUET Test"],
                "deficiency_rules": "DAE holders can apply for reserved technology and engineering seats under PEC guidelines.",
                "core_focus_areas": ["Calculus, Conic Sections, Vectors", "Electrodynamics, Waves, Thermodynamics", "Chemical kinetics and thermodynamics"],
                "foundational_projects": ["Arduino-based automated light switch or temperature sensor", "Structural load simulation on bridges using paper models"]
            },
            "stage_3_bachelors": {
                "title": "Bachelor's Degree (Years 1-4/5) - Engineering Design & Prototyping",
                "relevant_degrees": ["BE/BS Electrical Engineering", "BE/BS Mechanical Engineering", "BE/BS Civil Engineering", "BE/BS Mechatronics & Robotics", "BE/BS Chemical Engineering", "B.Arch (5 Years - Bachelor of Architecture - PCATP Accredited)"],
                "year_milestones": {
                    "year_1": "Engineering Mathematics, Applied Physics, Circuit Analysis, Engineering Drawing/CAD, Workshop practice.",
                    "year_2": "Discipline core: Thermodynamics/Fluid Mechanics (Mech), Signals & Systems/Electronics (EE), Structural Analysis (Civil), Architectural Studios (B.Arch).",
                    "year_3": "Control Systems, Machine Design, Embedded Microcontrollers, Geotechnical Engineering, Urban Planning, Industrial site visits.",
                    "year_4": "Final Year Design Project (FYDP) solving industrial problems; PEC accreditation review; hands-on fabrication."
                },
                "tech_stack_or_curriculum": ["MATLAB / Simulink", "AutoCAD", "SolidWorks (3D CAD)", "Ansys (FEA & CFD Simulation)", "Revit / Rhino (Architecture)", "LabVIEW", "C/Assembly for Embedded Systems"],
                "internship_strategy": "Mandatory 6-8 weeks summer internship at engineering plants (WAPDA, Descon, NESPAK, Engro, Fauji Fertilizer, Honda/Toyota).",
                "fyp_guidance": "Fabricate an autonomous robotic arm, a solar microgrid with inverter synchronization, or a sustainable earthquake-resistant structure design."
            },
            "stage_4_post_bachelors": {
                "title": "Post-Bachelor's & Career Advancement - Registered Professional Engineer (PE)",
                "entry_roles": ["Trainee Engineer", "Site Engineer", "Design Engineer", "Electrical Engineer", "Junior Architect"],
                "mid_senior_ladder": ["Project Engineer", "Lead Design Consultant", "Engineering Project Manager", "Chief Engineer / Director of Operations"],
                "certifications": ["PEC Registered Engineer (RE) transitioning to Professional Engineer (PE)", "Project Management Professional (PMP)", "LEED Green Associate (Architecture/Civil)", "FE / PE (USA NCEES Board Exam)"],
                "higher_education": ["MS in Engineering Management (MEM) or specialized MS in Renewable Energy / Robotics", "PhD in Structural Engineering or Nanotechnology"],
                "entrepreneurship_freelancing": ["Engineering consultancy firm", "Architectural studio or construction contracting company", "Industrial automation contracts"]
            }
        },
        {
            "id": "business_finance_commerce",
            "name": "Business, Finance & Accountancy",
            "icon": "📊",
            "description": "Chartered Accountancy, Corporate Finance, Investment Banking, Fintech, and Strategic Business Leadership.",
            "authority": "ICAP (CA Pakistan), ACCA Global (UK), CFA Institute (USA), HEC National Business Education Accreditation",
            "salary_range": "$50,000 - $140,000 / PKR 80k - 500k/month",
            "stage_1_matric": {
                "title": "Matric (Grades 9-10) - Commercial Awareness & Mathematics",
                "recommended_streams": ["Matric Arts / General with General Math", "Matric Science (Computer or Bio)"],
                "key_subjects": ["Mathematics (Percentages, Ratios, Interest formulas)", "English Language & Written Communication", "Economics/Commercial Geography"],
                "entry_test_prep_foundation": "Develop an early habit of reading business and economic news (Dawn Business, Bloomberg).",
                "early_habits": ["Track personal and household monthly budget in Excel", "Understand how interest rates, inflation, and currency exchange rates work"],
                "bridge_notes": "Students from both Science and Arts backgrounds are equally eligible for business and accounting."
            },
            "stage_2_intermediate": {
                "title": "Intermediate (Grades 11-12) - Principles of Accounting & Commerce",
                "eligible_streams": ["I.Com (Principles of Accounting, Commerce, Banking, Business Math)", "FSc Pre-Engineering / Pre-Medical", "ICS (Math, Stats, Economics)", "FA with Economics/Stats"],
                "required_entry_tests": ["IBA Karachi Aptitude Test", "LUMS LCAT / SAT", "NUST NET (Business & Social Sciences)", "ICAP AFC/PRC Entrance Assessment"],
                "deficiency_rules": "No deficiency courses needed: students with FSc Science can smoothly transition to BBA, Accounting, or CA with zero penalty.",
                "core_focus_areas": ["Double-entry bookkeeping, debit & credit rules, ledger accounting", "Business Mathematics & Commercial Statistics", "Microeconomics and Macroeconomics fundamentals"],
                "foundational_projects": ["Balance sheet and Profit & Loss statement for a hypothetical small retail business", "Stock market virtual portfolio tracking on PSX (Pakistan Stock Exchange)"]
            },
            "stage_3_bachelors": {
                "title": "Bachelor's / Professional Qualifying Stage - Financial Modeling & Strategy",
                "relevant_degrees": ["CA (Chartered Accountancy - ICAP: PRC -> CAF -> CFAP -> MSA)", "ACCA (Association of Chartered Certified Accountants - 13 Papers)", "BS Accounting & Finance", "BBA (Bachelor of Business Administration - 4 Years)", "BS FinTech (Financial Technology)", "BS Supply Chain Management"],
                "year_milestones": {
                    "year_1": "Financial Accounting, Microeconomics, Business Law, Principles of Management, Business Communication.",
                    "year_2": "Cost & Management Accounting, Corporate Finance, Marketing Management, Taxation, Business Analytics.",
                    "year_3": "Audit & Assurance, Financial Modeling in Excel, Organizational Behavior, Supply Chain Logistics, Investment Analysis.",
                    "year_4": "Strategic Business Leader (SBL), Capstone business case competition (LUMS/IBA), Corporate Governance, Industry Internship."
                },
                "tech_stack_or_curriculum": ["Advanced Excel (VBA, Power Query, Financial Models)", "ERP Systems (SAP, Oracle Financials)", "QuickBooks / Xero", "Power BI for Financial Reporting", "SQL / Python for FinTech"],
                "internship_strategy": "For CA/ACCA: 3-Year mandatory Articleship at Big 4 accounting firms (PwC / A.F. Ferguson, EY / Ford Rhodes, KPMG / Taseer Hadi, Deloitte / Yousuf Adil). For BBA: Corporate banking summer internship.",
                "fyp_guidance": "Formulate a comprehensive Corporate Valuation Model for a publicly listed company, or design a FinTech Micro-Lending wallet architecture."
            },
            "stage_4_post_bachelors": {
                "title": "Post-Bachelor's & Career Advancement - CFO & Investment Leadership",
                "entry_roles": ["Audit Associate", "Financial Analyst", "Management Trainee Officer (MTO)", "Accountant", "Brand Associate"],
                "mid_senior_ladder": ["Senior Financial Analyst", "Finance Manager / Controller", "Chief Financial Officer (CFO) / Managing Director"],
                "certifications": ["CA (Chartered Accountant - Fellow Member FCA)", "CFA (Chartered Financial Analyst - Levels 1, 2, 3)", "ACCA Fellow (FCCA)", "CMA (Certified Management Accountant)"],
                "higher_education": ["MBA (Master of Business Administration - IBA, LUMS, INSEAD, Harvard)", "MS in Finance / FinTech"],
                "entrepreneurship_freelancing": ["Taxation, Bookkeeping, and Financial Advisory consultancy for overseas businesses on Upwork ($40-$100/hr)", "Found a high-growth startup"]
            }
        },
        {
            "id": "law_civil_services_social_sciences",
            "name": "Law, Civil Services & Public Policy",
            "icon": "⚖️",
            "description": "Legal practice (LLB/Bar-at-Law), Judiciary, Civil Services (CSS/PMS), International Relations, and Public Policy.",
            "authority": "Pakistan Bar Council, HEC (LAT/GAT), FPSC (Federal Public Service Commission)",
            "salary_range": "$40,000 - $125,000 / PKR 70k - 450k/month",
            "stage_1_matric": {
                "title": "Matric (Grades 9-10) - Reading, Writing & Critical Reasoning",
                "recommended_streams": ["Matric Arts / Humanities", "Matric Science"],
                "key_subjects": ["English (Essay writing, Grammar)", "Pakistan Studies & History", "Urdu Literature & Expression"],
                "entry_test_prep_foundation": "Read newspapers daily (editorial columns in Dawn, The News); practice writing 300-word opinion summaries.",
                "early_habits": ["Participate in school debating and declamation contests", "Read books on world history and political systems"],
                "bridge_notes": "Strong language command and analytical thinking are the most critical assets for law and civil services."
            },
            "stage_2_intermediate": {
                "title": "Intermediate (Grades 11-12) - Humanities & HEC Law Admission Test (LAT)",
                "eligible_streams": ["FA (Humanities, Civics, History, Psychology, English Literature)", "FSc Pre-Engineering / Pre-Medical", "ICS", "I.Com"],
                "required_entry_tests": ["HEC LAT (Law Admission Test - Mandatory for 5-Year LLB)", "LUMS LAT & Admission Assessment", "PU Law College Entrance Test"],
                "deficiency_rules": "HEC LAT passing score is 50% (covers Essay, Personal Statement, MCQs on English, Pak Studies, Islamiat, General Knowledge, and Math). Open to ALL intermediate streams.",
                "core_focus_areas": ["Constitutional history and civil rights basics", "Argumentative essay writing and structured debate", "National and international current affairs"],
                "foundational_projects": ["Participate in Model United Nations (MUN) conferences", "Volunteer at legal aid clinics or social justice NGOs"]
            },
            "stage_3_bachelors": {
                "title": "Bachelor's Degree (Years 1-5) - Jurisprudence, Moot Courts & Advocacy",
                "relevant_degrees": ["LLB (5-Year Bachelor of Laws - HEC Accredited)", "BS International Relations (BSIR)", "BS Public Policy & Governance", "BS Psychology (Clinical/Organizational)"],
                "year_milestones": {
                    "year_1": "Introduction to Law & Legal Systems, Islamic Jurisprudence, English Jurisprudence, Constitutional Law I.",
                    "year_2": "Law of Contract, Law of Torts, Criminal Law, Human Rights Law, Legal Drafting basics.",
                    "year_3": "Civil Procedure Code (CPC), Criminal Procedure Code (CrPC), Law of Evidence (Qanun-e-Shahadat), Administrative Law, Moot Court competitions.",
                    "year_4": "Corporate Law, International Law, Labor & Environmental Law, Intensive legal drafting of plaints and petitions.",
                    "year_5": "Bar Vocational Course, Advanced Court Chamber Internship, Mock Trial Advocacy, Final Law Capstone Thesis."
                },
                "tech_stack_or_curriculum": ["Legal Research (Pakistan Law Site - PLD/SCMR)", "Legal Drafting & Case Analysis", "Public Speaking & Cross-Examination", "Westlaw / LexisNexis"],
                "internship_strategy": "Mandatory 6-month pupillage with Senior Advocates of the High Court and legal chamber practice.",
                "fyp_guidance": "Draft a comprehensive comparative analysis of constitutional rights protections or commercial arbitration reform in emerging markets."
            },
            "stage_4_post_bachelors": {
                "title": "Post-Bachelor's & Career Advancement - High Court Advocate & Civil Bureaucracy",
                "entry_roles": ["Advocate Lower Courts", "Legal Associate", "Civil Services Probationer (after CSS/PMS)", "Policy Research Officer"],
                "mid_senior_ladder": ["Advocate High Court (after 2 years active practice)", "Senior Legal Counsel", "Sessions Judge / Judicial Magistrate", "Federal Secretary (BPS-21/22) / Advocate Supreme Court"],
                "certifications": ["Bar Council License (Subordinate Courts -> High Court -> Supreme Court)", "Bar-at-Law (Lincoln's Inn / Middle Temple UK)", "CSS Examination (FPSC BPS-17 Allocation: PAS, PSP, FSP, IRS, Customs)", "Civil Judgeship Examination"],
                "higher_education": ["LLM (Master of Laws - Corporate / Human Rights / Commercial Law)", "PhD in Constitutional Jurisprudence"],
                "entrepreneurship_freelancing": ["Found an independent Law Chamber / Corporate Legal Consultancy", "International arbitration advisor"]
            }
        },
        {
            "id": "pure_sciences_mathematics",
            "name": "Pure Sciences & Mathematics",
            "icon": "🔬",
            "description": "Mathematics, Theoretical Physics, Chemistry, Actuarial Science, and Scientific Research.",
            "authority": "HEC, Pakistan Mathematical Society, National Institute of Physics",
            "salary_range": "$50,000 - $130,000 / PKR 75k - 420k/month",
            "stage_1_matric": {
                "title": "Matric (Grades 9-10) - Pure Scientific Inquiry",
                "recommended_streams": ["Matric Science (Physics, Chemistry, Math)"],
                "key_subjects": ["Mathematics (Proofs, Geometric Theorems, Number theory)", "Physics", "Chemistry"],
                "entry_test_prep_foundation": "Develop curiosity for 'why' formulas work rather than rote memorization.",
                "early_habits": ["Solve non-standard mathematical competition problems (Kangaroo Math / Olympiad)", "Read popular science books (e.g. Feynman, Sagan)"],
                "bridge_notes": "Foundation for fundamental breakthroughs in technology, cryptography, and quantitative finance."
            },
            "stage_2_intermediate": {
                "title": "Intermediate (Grades 11-12) - Advanced Calculus & Rigorous Science",
                "eligible_streams": ["FSc Pre-Engineering", "ICS (Math, Stats, Physics)", "FSc Pre-Medical (with Additional Math)"],
                "required_entry_tests": ["NUST NET (Basic & Applied Sciences)", "Quaid-i-Azam University (QAU) Admission Test", "PU Mathematics Test", "COMSATS"],
                "deficiency_rules": "Intermediate Mathematics with >60% is strictly required for BS Mathematics, BS Physics, and Actuarial Science.",
                "core_focus_areas": ["Differential and Integral Calculus", "Linear Algebra and Matrices", "Classical Mechanics and Electrodynamics"],
                "foundational_projects": ["Mathematical modeling of epidemiological spread using differential equations", "Physics simulation of double pendulum chaos in Python"]
            },
            "stage_3_bachelors": {
                "title": "Bachelor's Degree (Years 1-4) - Theoretical Proofs & Quantitative Analysis",
                "relevant_degrees": ["BS Mathematics (Pure & Applied)", "BS Physics", "BS Actuarial Science & Risk Management", "BS Chemistry", "BS Statistics & Quantitative Economics"],
                "year_milestones": {
                    "year_1": "Real Analysis I, Abstract Algebra (Groups/Rings), Calculus III, Computational Physics.",
                    "year_2": "Complex Analysis, Differential Equations, Classical Mechanics, Probability Theory, Numerical Methods.",
                    "year_3": "Topology, Quantum Mechanics, Actuarial Risk Modeling, Scientific Computing (MATLAB/Python), Mathematical Statistics.",
                    "year_4": "Undergraduate Research Thesis, Cryptographic Algorithms, Financial Mathematics, Machine Learning Theory."
                },
                "tech_stack_or_curriculum": ["MATLAB", "Wolfram Mathematica", "Python (NumPy, SciPy, SymPy)", "LaTeX for Scientific Publishing", "R Language"],
                "internship_strategy": "Summer Research Fellowships at atomic energy centers (PINSTECH), scientific institutes, or insurance risk firms.",
                "fyp_guidance": "Publishable theoretical research on mathematical cryptography, quantum entanglement simulation, or actuarial solvency modeling."
            },
            "stage_4_post_bachelors": {
                "title": "Post-Bachelor's & Career Advancement - Quantitative Analyst & Scientist",
                "entry_roles": ["Quantitative Analyst (Quant)", "Actuarial Analyst", "Data Modeler", "Research Scientist", "Lecturer in Mathematics/Physics"],
                "mid_senior_ladder": ["Senior Quant Researcher", "Chief Risk Officer", "Lead Scientist / Principal Investigator", "Tenured University Professor"],
                "certifications": ["Society of Actuaries (SOA) Exams (P, FM, FAM, ASTAM)", "Chartered Enterprise Risk Analyst (CERA)"],
                "higher_education": ["MPhil / MS in Applied Mathematics or Quantum Information", "PhD with International Fellowship (DAAD, Fulbright, Monbukagakusho)"],
                "entrepreneurship_freelancing": ["Quantitative algorithmic trading consultant", "Scientific statistical analysis consultancy for pharmaceutical trials"]
            }
        }
    ],
    "ann_role_mapping": {
        "Applications Developer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Software Engineering (BSSE) / BSCS",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering / FSc Pre-Medical (with Math Bridge)",
            "key_skills": ["Java", "C# / .NET", "Python", "SQL", "REST APIs", "System Architecture"]
        },
        "Business Intelligence Analyst": {
            "domain_id": "computer_science_it",
            "sub_track_id": "data_science",
            "recommended_degree": "BS Data Science / BS Business Analytics",
            "required_intermediate_stream": "ICS (Stats/Math) / I.Com / FSc Pre-Engineering",
            "key_skills": ["Power BI", "Tableau", "SQL", "Data Warehousing", "DAX", "Business KPIs"]
        },
        "Business Systems Analyst": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Information Technology / BSSE / BBA",
            "required_intermediate_stream": "ICS / I.Com / FSc",
            "key_skills": ["Requirement Gathering", "UML Modeling", "Agile / Scrum", "BPMN", "System Integration"]
        },
        "CRM Business Analyst": {
            "domain_id": "business_finance_commerce",
            "sub_track_id": None,
            "recommended_degree": "BBA / BS Information Systems",
            "required_intermediate_stream": "I.Com / ICS / FA / FSc",
            "key_skills": ["Salesforce", "HubSpot", "Customer Journey Mapping", "Data Analytics", "Workflow Automation"]
        },
        "CRM Technical Developer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Computer Science / BSSE",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["Apex (Salesforce)", "JavaScript", "CRM APIs", "SOQL", "Lightning Web Components"]
        },
        "Data Architect": {
            "domain_id": "computer_science_it",
            "sub_track_id": "data_science",
            "recommended_degree": "BS Computer Science / MS Data Engineering",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["Data Modeling", "Apache Spark", "Snowflake", "ETL Pipelines", "Data Governance"]
        },
        "Database Administrator": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cloud_devops",
            "recommended_degree": "BS Computer Science / BS Information Technology",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering / DAE",
            "key_skills": ["PostgreSQL", "Oracle DBA", "MySQL", "Backup & Recovery", "Query Optimization", "Linux"]
        },
        "Database Developer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Computer Science / BSSE",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["Advanced SQL", "PL/SQL", "T-SQL", "Stored Procedures", "Triggers", "Database Indexing"]
        },
        "Database Manager": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cloud_devops",
            "recommended_degree": "BS Information Technology / MS IT Management",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["Database Security", "Enterprise Scaling", "Cloud Databases (AWS RDS)", "Disaster Recovery"]
        },
        "Design & UX": {
            "domain_id": "computer_science_it",
            "sub_track_id": "ui_ux_design",
            "recommended_degree": "BS Product Design / BFA Communication Design / BSCS",
            "required_intermediate_stream": "FA / ICS / FSc / I.Com (All eligible)",
            "key_skills": ["Figma", "User Research", "Wireframing", "Interaction Design", "Usability Testing"]
        },
        "E-Commerce Analyst": {
            "domain_id": "computer_science_it",
            "sub_track_id": "data_science",
            "recommended_degree": "BS E-Commerce / BBA / BS Data Science",
            "required_intermediate_stream": "I.Com / ICS / FSc",
            "key_skills": ["Google Analytics 4", "Conversion Rate Optimization (CRO)", "Shopify", "SQL", "SEO Analysis"]
        },
        "Information Security Analyst": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cybersecurity",
            "recommended_degree": "BS Cybersecurity / BS Information Security",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["SIEM (Splunk)", "Vulnerability Scanning", "Network Defense", "Incident Response", "Firewalls"]
        },
        "Information Technology Auditor": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cybersecurity",
            "recommended_degree": "BS Information Systems / BS Accounting & Finance (CISA)",
            "required_intermediate_stream": "I.Com / ICS / FSc",
            "key_skills": ["CISA Framework", "ISO 27001", "IT Compliance", "Risk Assessment", "Audit Logging"]
        },
        "Information Technology Manager": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cloud_devops",
            "recommended_degree": "BSIT / BSCS + MBA / Project Management",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["ITIL Foundation", "Budgeting", "Team Leadership", "Cloud Infrastructure Strategy", "Vendor Management"]
        },
        "Mobile Applications Developer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "mobile_app",
            "recommended_degree": "BS Computer Science / BSSE",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering / FSc Pre-Med",
            "key_skills": ["Flutter (Dart)", "Android (Kotlin)", "iOS (Swift)", "REST APIs", "Firebase", "State Management"]
        },
        "Network Engineer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cloud_devops",
            "recommended_degree": "BS Telecommunications / BS Computer Engineering / BSCS",
            "required_intermediate_stream": "FSc Pre-Engineering / ICS (Physics)",
            "key_skills": ["Cisco CCNA", "Routing & Switching (BGP, OSPF)", "TCP/IP", "Wireshark", "Subnetting", "VPNs"]
        },
        "Network Security Administrator": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cybersecurity",
            "recommended_degree": "BS Cybersecurity / BS Computer Science",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["NextGen Firewalls (Palo Alto, Fortinet)", "Intrusion Detection (IDS/IPS)", "Zero Trust", "SSL/TLS"]
        },
        "Network Security Engineer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cybersecurity",
            "recommended_degree": "BS Cybersecurity / BS Information Security",
            "required_intermediate_stream": "FSc Pre-Engineering / ICS",
            "key_skills": ["Cryptographic Protocols", "Penetration Testing", "Security Architecture", "Cloud Security", "Linux Hardening"]
        },
        "Portal Administrator": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Information Technology / BSCS",
            "required_intermediate_stream": "ICS / I.Com / FSc",
            "key_skills": ["Web Servers (Nginx, Apache)", "CMS Platforms (WordPress, Drupal)", "User Access Control", "SSL Management"]
        },
        "Programmer Analyst": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Computer Science / BSSE",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["Algorithms", "Object-Oriented Programming (Java/Python)", "System Debugging", "Technical Documentation"]
        },
        "Project Manager": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Software Engineering / BBA + PMP",
            "required_intermediate_stream": "Any Intermediate Stream",
            "key_skills": ["Agile / Scrum Master", "Jira", "Risk Management", "Stakeholder Communication", "Resource Allocation"]
        },
        "Quality Assurance Associate": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Software Engineering / BSCS",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["Manual Testing", "Test Case Authoring", "Bug Tracking (Jira)", "Regression Testing", "API Testing (Postman)"]
        },
        "Software Developer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Computer Science (BSCS) / BSSE",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering / Pre-Med (Math Bridge)",
            "key_skills": ["Python / C++", "Data Structures", "Git", "REST APIs", "SQL Databases", "Unit Testing"]
        },
        "Software Engineer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Software Engineering (BSSE) / BSCS",
            "required_intermediate_stream": "FSc Pre-Engineering / ICS",
            "key_skills": ["Software Architecture", "Clean Code & Design Patterns", "CI/CD", "Docker", "Microservices", "DSA"]
        },
        "Software Quality Assurance (QA) / Testing": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Software Engineering / BSCS",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["Selenium / Cypress", "Automated Testing", "Performance Testing (JMeter)", "CI/CD Test Pipelines", "Python/JS"]
        },
        "Software Systems Engineer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cloud_devops",
            "recommended_degree": "BS Computer Engineering / BSCS",
            "required_intermediate_stream": "FSc Pre-Engineering / ICS",
            "key_skills": ["Operating System Internals", "Distributed Systems", "C++ / Rust", "Concurrency & Threading", "Linux Kernel"]
        },
        "Solutions Architect": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cloud_devops",
            "recommended_degree": "BS Computer Science + AWS Certified Solutions Architect",
            "required_intermediate_stream": "FSc Pre-Engineering / ICS",
            "key_skills": ["Enterprise Architecture", "Cloud Migration (AWS/Azure)", "High Availability", "Security Compliance", "Cost Engineering"]
        },
        "Systems Analyst": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Computer Science / BS Information Systems",
            "required_intermediate_stream": "ICS / FSc / I.Com",
            "key_skills": ["System Specifications", "Data Flow Diagrams (DFD)", "Feasibility Studies", "Database Design", "Client Consulting"]
        },
        "Systems Security Administrator": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cybersecurity",
            "recommended_degree": "BS Cybersecurity / BS Information Technology",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering",
            "key_skills": ["Identity & Access Management (IAM)", "Active Directory Security", "Endpoint Protection", "Linux Hardening"]
        },
        "Technical Engineer": {
            "domain_id": "engineering_architecture",
            "sub_track_id": None,
            "recommended_degree": "BE Electrical / Mechanical / Electronic Engineering",
            "required_intermediate_stream": "FSc Pre-Engineering / DAE",
            "key_skills": ["Hardware Diagnostics", "Circuit Analysis", "PLC Automation", "Technical Maintenance", "Field Engineering"]
        },
        "Technical Services/Help Desk/Tech Support": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cloud_devops",
            "recommended_degree": "BS Information Technology / DAE / Associate Degree",
            "required_intermediate_stream": "ICS / FSc / I.Com / DAE",
            "key_skills": ["Hardware Troubleshooting", "Windows/Linux Desktop Support", "Network Connectivity", "Customer Service"]
        },
        "Technical Support": {
            "domain_id": "computer_science_it",
            "sub_track_id": "cloud_devops",
            "recommended_degree": "BS Information Technology / Diploma in IT",
            "required_intermediate_stream": "Any Intermediate Stream",
            "key_skills": ["Ticketing Systems (ServiceNow/Zendesk)", "Remote Desktop Diagnostics", "DNS & Network Troubleshooting"]
        },
        "UX Designer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "ui_ux_design",
            "recommended_degree": "BS Human-Computer Interaction / BFA / BSCS",
            "required_intermediate_stream": "FA / ICS / FSc / I.Com (All eligible)",
            "key_skills": ["Figma", "User Journey Mapping", "Information Architecture", "Prototyping", "Design Systems", "Usability Testing"]
        },
        "Web Developer": {
            "domain_id": "computer_science_it",
            "sub_track_id": "fullstack_web",
            "recommended_degree": "BS Software Engineering / BSCS / BSIT",
            "required_intermediate_stream": "ICS / FSc Pre-Engineering / Pre-Med (Math Bridge)",
            "key_skills": ["HTML5/CSS3", "JavaScript / TypeScript", "React.js", "Node.js or Python", "Tailwind CSS", "Git / GitHub"]
        }
    }
}

with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
    json.dump(DATA, f, indent=2, ensure_ascii=False)

print(f"Successfully generated {OUTPUT_PATH}!")
print(f"Total domains: {len(DATA['domains'])}")
print(f"Total CS sub-tracks: {len(DATA['domains'][0]['sub_tracks'])}")
print(f"Total mapped ANN roles: {len(DATA['ann_role_mapping'])}")
