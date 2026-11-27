"""
Comprehensive Multi-Domain Career Knowledge Base & Verified Roadmaps
Verified against official educational authorities and industry standards:
- Technology: roadmap.sh, IEEE Computer Society, ACM, Harvard CS50
- Engineering: Pakistan Engineering Council (PEC), Washington Accord, ABET
- Medical: Pakistan Medical & Dental Council (PM&DC), CPSP (FCPS)
- Business/Finance: Institute of Chartered Accountants of Pakistan (ICAP), ACCA Global
- Creative Design: Pakistan Council of Architects & Town Planners (PCATP), Interaction Design Foundation
- Law/Social: Higher Education Commission (HEC Law Admission Test), Pakistan Bar Council

Includes both "Student Easy Guide" (simplified 3-step action points) and
in-depth 4-phase milestone checklists.
"""

DOMAIN_KNOWLEDGE_BASE = {
    "cs_it": {
        "id": "cs_it",
        "title": "Computer Science & Information Technology",
        "icon": "💻",
        "category": "Technology & Computing",
        "verified_authority": "roadmap.sh, ACM, IEEE Computer Society",
        "description": "The fastest-growing domain worldwide encompassing software engineering, artificial intelligence, cybersecurity, cloud architecture, and data science.",
        "future_outlook": "High global demand, remote work opportunities, and rapid innovation in generative AI, cloud computing, and autonomous systems.",
        "salary_range": "Rs. 90,000 to Rs. 450,000+ / month (Entry to Senior), $35k - $120k+ for remote global roles",
        
        "student_easy_guide": {
            "headline": "How to Become a Software / Tech Professional in 4 Simple Steps",
            "step_1_school": "In Matric (9th-10th), score >75% with a focus on Mathematics and Computer Studies. Learn touch typing and write your first basic Python code.",
            "step_2_college": "Choose ICS (Computer Science) or FSc Pre-Engineering. Master Intermediate Mathematics and prepare for entry tests like FAST-NU, NUST-NET, and ECAT.",
            "step_3_university": "Enroll in BS Computer Science (BSCS) or BS Software Engineering (BSSE). In Years 2-3, solve 100+ LeetCode problems and build 3 complete projects on GitHub.",
            "step_4_career": "Complete a summer tech internship, learn Git and Cloud tools (AWS/Docker), and start applying as an Associate Software Engineer or AI Specialist.",
            "pro_tip": "Don't just memorize theory! Create a free GitHub account early and upload working code for every project you build.",
            "mistakes_to_avoid": [
                "Waiting until final year to start coding practical projects.",
                "Ignoring Data Structures and Algorithms (DSA), which are mandatory for technical job interviews.",
                "Relying solely on university GPA without building a personal portfolio."
            ]
        },

        "verified_resources": [
            {
                "name": "roadmap.sh (Developer Roadmaps)",
                "url": "https://roadmap.sh",
                "tag": "Interactive Roadmap",
                "desc": "Google-recommended community guides for Frontend, Backend, AI, DevOps, and Full-Stack."
            },
            {
                "name": "Harvard CS50: Introduction to Computer Science",
                "url": "https://cs50.harvard.edu/x",
                "tag": "Free World-Class Course",
                "desc": "The gold standard free introduction to C, Python, SQL, algorithms, and web development."
            },
            {
                "name": "freeCodeCamp",
                "url": "https://www.freecodecamp.org",
                "tag": "Free Interactive Certifications",
                "desc": "Learn Responsive Web Design, JavaScript Algorithms, and Machine Learning by coding."
            },
            {
                "name": "LeetCode / HackerRank",
                "url": "https://leetcode.com",
                "tag": "Interview Prep",
                "desc": "Essential platform for practicing coding interview questions and problem-solving."
            }
        ],

        "matric_prerequisites": {
            "recommended_group": "Science with Computer Studies or Mathematics",
            "key_subjects": ["Mathematics", "Computer Science", "Physics", "English"],
            "target_score": "75%+ for merit admission into top intermediate colleges."
        },
        "intermediate_prerequisites": {
            "recommended_tracks": [
                "ICS (Computer Science, Mathematics, Physics or Statistics) — Optimal",
                "FSc Pre-Engineering (Mathematics, Physics, Chemistry) — Excellent flexibility",
                "FSc Pre-Medical (Eligible in most universities with basic math bridge course)"
            ],
            "entrance_tests": ["FAST-NU Entry Test", "NUST NET (Computing)", "ECAT (UET)", "NTS-NAT-ICS", "PUCIT / GIKI Test"],
            "focus_areas": ["Intermediate Mathematics (Calculus, Trigonometry, Vectors)", "Analytical Reasoning", "Basic Programming"]
        },
        "bachelor_degrees": [
            {
                "degree": "BS Computer Science (BSCS)",
                "duration": "4 Years",
                "focus": "Core algorithms, computation theory, artificial intelligence, operating systems, compiler design."
            },
            {
                "degree": "BS Software Engineering (BSSE)",
                "duration": "4 Years",
                "focus": "Software architecture, agile engineering, quality assurance, system design, enterprise development."
            },
            {
                "degree": "BS Artificial Intelligence (BSAI)",
                "duration": "4 Years",
                "focus": "Machine learning, deep learning, computer vision, natural language processing, robotics."
            },
            {
                "degree": "BS Cybersecurity (BSCS-Cyber)",
                "duration": "4 Years",
                "focus": "Network defense, digital forensics, ethical hacking, cryptography, security operations."
            },
            {
                "degree": "BS Data Science (BSDS)",
                "duration": "4 Years",
                "focus": "Big data analytics, predictive modeling, data engineering, statistical inference."
            }
        ],
        "roadmap": [
            {
                "phase": "Phase 1: High School / Matric Foundation",
                "duration": "Grades 9 - 10",
                "items": [
                    "Build solid foundation in Mathematics (Algebra, Coordinate Geometry).",
                    "Choose Science with Computer Studies if offered by your board.",
                    "Learn touch typing (target 40+ words per minute) and basic computer literacy.",
                    "Explore starter coding using Scratch or Python basics (variables, loops, conditionals)."
                ]
            },
            {
                "phase": "Phase 2: Intermediate / FSc & University Preparation",
                "duration": "Grades 11 - 12 (HSSC / A-Level)",
                "items": [
                    "Enroll in ICS (Computer, Math, Physics/Stats) or FSc Pre-Engineering.",
                    "Master intermediate Calculus, Functions, and Analytical Geometry.",
                    "Learn C++ or Python programming basics (arrays, functions, basic OOP).",
                    "Prepare for university entry tests (FAST-NU, NUST-NET, ECAT) 4-6 months before board exams."
                ]
            },
            {
                "phase": "Phase 3: University Degree & Core Milestones",
                "duration": "Bachelor's Year 1 - 4",
                "items": [
                    "Year 1: Master Object-Oriented Programming (OOP) and Discrete Mathematics.",
                    "Year 2: Master Data Structures & Algorithms (DSA); solve 100+ problems on LeetCode/HackerRank.",
                    "Year 3: Build 2-3 full-stack portfolio projects; learn Git/GitHub, Docker, and REST APIs.",
                    "Year 3 Summer: Secure an industry software engineering or data internship.",
                    "Year 4: Complete an innovative, industry-relevant Final Year Project (FYP)."
                ]
            },
            {
                "phase": "Phase 4: Industry Specialization & Career Launch",
                "duration": "Early Career (0 - 3 Years)",
                "items": [
                    "Earn professional certifications (AWS Cloud Practitioner, CompTIA Security+, Google Data Analytics).",
                    "Prepare for technical interviews (System Design, DSA coding interviews, behavioral).",
                    "Contribute to open-source software repositories on GitHub.",
                    "Target roles: Full-Stack Developer, AI/ML Engineer, Cloud Solutions Architect, DevOps Engineer."
                ]
            }
        ],
        "top_careers": [
            "Software Engineer / Developer",
            "AI / Machine Learning Engineer",
            "Data Scientist / Analyst",
            "Cybersecurity Analyst",
            "Cloud Solutions Architect",
            "DevOps Engineer",
            "Mobile App Developer"
        ],
        "key_skills": ["Python", "JavaScript / TypeScript", "Data Structures & Algorithms", "SQL / Databases", "Cloud Computing", "Problem Solving"]
    },

    "engineering": {
        "id": "engineering",
        "title": "Engineering & Technology",
        "icon": "⚙️",
        "category": "Core Engineering & Physical Sciences",
        "verified_authority": "Pakistan Engineering Council (PEC), Washington Accord, ABET",
        "description": "Disciplines that design, construct, and maintain machines, electrical grids, infrastructure, robotics, and industrial automation systems.",
        "future_outlook": "High demand in renewable energy, electric vehicles, industrial IoT, infrastructure development, microelectronics, and mechatronics.",
        "salary_range": "Rs. 80,000 to Rs. 400,000+ / month (Mid-level to Senior Plant/Project Engineer)",
        
        "student_easy_guide": {
            "headline": "How to Become a Licensed Engineer in 4 Simple Steps",
            "step_1_school": "In Matric (9th-10th), score >80% in Mathematics and Physics. Develop curiosity about how machines and electrical circuits work.",
            "step_2_college": "Choose FSc Pre-Engineering (Math, Physics, Chemistry). Master Calculus and Mechanics; prepare for ECAT, NUST NET-Engineering, or GIKI tests.",
            "step_3_university": "Enroll in a PEC-accredited BE/BS Engineering program (Electrical, Mechanical, Mechatronics, or Civil). Master CAD software (SolidWorks/AutoCAD) and complete lab practicums.",
            "step_4_career": "Register with the Pakistan Engineering Council (PEC) as a Registered Engineer (RE), complete plant internships, and launch into industrial design or operations.",
            "pro_tip": "Always verify that your chosen university engineering degree is strictly accredited by the Pakistan Engineering Council (PEC) under Level-II (Washington Accord).",
            "mistakes_to_avoid": [
                "Enrolling in an engineering program without verifying PEC accreditation.",
                "Neglecting practical computer skills like CAD modeling, MATLAB, and PLC programming.",
                "Ignoring safety and environmental standards in design engineering."
            ]
        },

        "verified_resources": [
            {
                "name": "PEC Official Portal",
                "url": "https://www.pec.org.pk",
                "tag": "Accreditation & Licensing",
                "desc": "Official directory of PEC-accredited universities, Washington Accord Level-II status, and registration rules."
            },
            {
                "name": "MIT OpenCourseWare (Engineering)",
                "url": "https://ocw.mit.edu",
                "tag": "Free University Lectures",
                "desc": "Complete lecture series and notes on Circuits, Thermodynamics, and Mechanics from MIT."
            },
            {
                "name": "AutoCAD & SolidWorks Student Portal",
                "url": "https://www.autodesk.com/education",
                "tag": "Design Software",
                "desc": "Free educational access to industry-standard 2D/3D CAD design tools."
            }
        ],

        "matric_prerequisites": {
            "recommended_group": "Science with Biology or Computer (Pre-Engineering track)",
            "key_subjects": ["Mathematics", "Physics", "Chemistry", "English"],
            "target_score": "80%+ in Mathematics and Physics."
        },
        "intermediate_prerequisites": {
            "recommended_tracks": [
                "FSc Pre-Engineering (Mathematics, Physics, Chemistry) — Primary Track",
                "A-Levels with Mathematics, Physics, Chemistry"
            ],
            "entrance_tests": ["ECAT (UET)", "NUST NET (Engineering)", "GIKI Engineering Test", "PIEAS Entrance Exam"],
            "focus_areas": ["Differential & Integral Calculus", "Electromagnetism & Optics", "Mechanics & Kinetics"]
        },
        "bachelor_degrees": [
            {
                "degree": "BE / BS Electrical Engineering",
                "duration": "4 Years (PEC Accredited)",
                "focus": "Power generation, control systems, telecommunications, signal processing, microelectronics."
            },
            {
                "degree": "BE / BS Mechanical Engineering",
                "duration": "4 Years (PEC Accredited)",
                "focus": "Thermodynamics, fluid mechanics, CAD/CAM design, robotics, HVAC, automotive engineering."
            },
            {
                "degree": "BE / BS Mechatronics & Robotics",
                "duration": "4 Years (PEC Accredited)",
                "focus": "Integration of mechanical systems, electronics, embedded software, automation, and sensors."
            },
            {
                "degree": "BE / BS Civil Engineering",
                "duration": "4 Years (PEC Accredited)",
                "focus": "Structural design, geotechnical engineering, transportation highways, hydraulics, environmental construction."
            },
            {
                "degree": "BE / BS Chemical / Materials Engineering",
                "duration": "4 Years (PEC Accredited)",
                "focus": "Process engineering, petrochemicals, nanotechnology, polymers, materials science."
            }
        ],
        "roadmap": [
            {
                "phase": "Phase 1: High School / Matric Foundation",
                "duration": "Grades 9 - 10",
                "items": [
                    "Focus intensely on Physics (Mechanics, Electricity, Magnetism) and Mathematics.",
                    "Participate in science exhibitions, robotics clubs, or DIY hardware projects.",
                    "Achieve high overall board percentage (>80%) to ensure admission into top pre-engineering colleges."
                ]
            },
            {
                "phase": "Phase 2: Intermediate / FSc Pre-Engineering",
                "duration": "Grades 11 - 12",
                "items": [
                    "Complete FSc Pre-Engineering with focus on Calculus, Differential Equations, and Physical Chemistry.",
                    "Practice past ECAT / NUST-NET papers with strict time management.",
                    "Understand conceptual physics instead of rote memorization.",
                    "Apply to Pakistan Engineering Council (PEC) accredited universities (NUST, UET, GIKI, PIEAS, FAST)."
                ]
            },
            {
                "phase": "Phase 3: University Engineering Milestones",
                "duration": "Bachelor's Year 1 - 4",
                "items": [
                    "Master engineering software: AutoCAD, SolidWorks, MATLAB, Proteus, ANSYS.",
                    "Complete hands-on engineering workshop practice and laboratory modules.",
                    "Join student engineering societies (IEEE, ASME, Formula Student, Shell Eco-marathon).",
                    "Undertake summer industrial training at manufacturing plants, power grids, or telecom facilities.",
                    "Execute a working hardware/prototype Final Year Design Project (FYDP)."
                ]
            },
            {
                "phase": "Phase 4: Professional Licensing & Industry Practice",
                "duration": "Early Career (0 - 3 Years)",
                "items": [
                    "Register with Pakistan Engineering Council (PEC) as a Registered Engineer (RE).",
                    "Pursue international certifications: FE (Fundamentals of Engineering), Six Sigma Green Belt, PMP.",
                    "Target roles: Electrical Design Engineer, Maintenance Engineer, Site Structural Engineer, Automation Specialist.",
                    "Explore postgraduate MS/MPhil in specialized niches (Renewable Energy, Smart Grids, Advanced Robotics)."
                ]
            }
        ],
        "top_careers": [
            "Electrical & Electronics Engineer",
            "Mechanical Systems Engineer",
            "Mechatronics & Automation Specialist",
            "Structural / Civil Engineer",
            "Embedded Systems Hardware Engineer",
            "Power Plant Operations Engineer"
        ],
        "key_skills": ["CAD / 3D Modeling", "MATLAB / Simulink", "Circuit Design", "Thermodynamics", "Project Management", "PLC Programming"]
    },

    "medical_health": {
        "id": "medical_health",
        "title": "Medical & Health Sciences",
        "icon": "🩺",
        "category": "Healthcare & Life Sciences",
        "verified_authority": "Pakistan Medical and Dental Council (PM&DC), CPSP (FCPS)",
        "description": "Essential clinical, diagnostic, pharmaceutical, and bio-technological fields focused on human health, disease prevention, and clinical therapies.",
        "future_outlook": "Continuous high social prestige and necessity, expanding healthcare sector, growing clinical trials, and breakthrough genomics.",
        "salary_range": "Rs. 70,000 (House Officer) to Rs. 500,000+ / month (Consultant Specialist / Private Practice)",
        
        "student_easy_guide": {
            "headline": "How to Become a Doctor or Healthcare Specialist in 4 Simple Steps",
            "step_1_school": "In Matric (9th-10th), take Science with Biology and score >85%. Build deep understanding of cellular biology and chemistry.",
            "step_2_college": "Choose FSc Pre-Medical (Biology, Chemistry, Physics). Focus intensely on textbook lines and prepare rigorously for the MDCAT entrance exam.",
            "step_3_university": "Complete your 5-Year MBBS / BDS clinical degree (or Pharm-D / DPT / BS Biotechnology). Complete your mandatory 1-Year Paid House Job.",
            "step_4_career": "Obtain your PM&DC Permanent License, clear FCPS Part-1 for residency specialization (Cardiology, Surgery, Pediatrics) or USMLE/PLAB for overseas practice.",
            "pro_tip": "If MBBS merit is out of reach, look into Doctor of Pharmacy (Pharm-D), DPT, BS Biomedical Engineering, or BS Biotechnology — all offer superb clinical and research careers!",
            "mistakes_to_avoid": [
                "Ignoring English and Logical Reasoning sections on the MDCAT.",
                "Starting MDCAT preparation too late after board examinations.",
                "Overlooking allied medical specialties like Biotechnology, Medical Imaging, and Clinical Nutrition."
            ]
        },

        "verified_resources": [
            {
                "name": "PM&DC Official Portal",
                "url": "https://pmdc.pk",
                "tag": "Medical Regulation",
                "desc": "Official PM&DC MDCAT curriculum, list of recognized public/private medical colleges, and licensing rules."
            },
            {
                "name": "CPSP Official Portal",
                "url": "https://cpsp.edu.pk",
                "tag": "Postgraduate Training",
                "desc": "Official examination schedule and requirements for FCPS Part-1, IMM, and FCPS Part-2 specialty fellowships."
            },
            {
                "name": "Khan Academy MCAT & Health",
                "url": "https://www.khanacademy.org/science/health-and-medicine",
                "tag": "Free Clinical Prep",
                "desc": "Free interactive video lectures covering Human Anatomy, Physiology, and Medical Biochemistry."
            }
        ],

        "matric_prerequisites": {
            "recommended_group": "Science with Biology (Mandatory for Medical track)",
            "key_subjects": ["Biology", "Chemistry", "Physics", "English"],
            "target_score": "85%+ in Biology and Chemistry."
        },
        "intermediate_prerequisites": {
            "recommended_tracks": [
                "FSc Pre-Medical (Biology, Chemistry, Physics) — Mandatory for MBBS/BDS",
                "A-Levels with Biology, Chemistry, Physics"
            ],
            "entrance_tests": ["MDCAT (Medical & Dental Colleges Admission Test)", "NUMS Entry Test", "AKU Test"],
            "focus_areas": ["Human Anatomy & Physiology", "Organic Chemistry & Biochemistry", "Genetics", "Physics (Wave Optics, Nuclear)"]
        },
        "bachelor_degrees": [
            {
                "degree": "MBBS (Bachelor of Medicine, Bachelor of Surgery)",
                "duration": "5 Years + 1 Year House Job",
                "focus": "Internal medicine, general surgery, pediatrics, pathology, clinical diagnostics."
            },
            {
                "degree": "BDS (Bachelor of Dental Surgery)",
                "duration": "4 Years + 1 Year House Job",
                "focus": "Oral surgery, orthodontics, periodontology, dental prosthetics."
            },
            {
                "degree": "Pharm-D (Doctor of Pharmacy)",
                "duration": "5 Years",
                "focus": "Pharmacology, clinical pharmacokinetics, pharmaceutical manufacturing, drug regulation."
            },
            {
                "degree": "BS Biotechnology / Bioinformatics",
                "duration": "4 Years",
                "focus": "Genetic engineering, molecular biology, computational genomics, vaccine development."
            },
            {
                "degree": "BS Biomedical Engineering",
                "duration": "4 Years",
                "focus": "Medical imaging devices, prosthetics, biomechanics, clinical instrumentation."
            },
            {
                "degree": "Doctor of Physical Therapy (DPT)",
                "duration": "5 Years",
                "focus": "Musculoskeletal rehabilitation, biomechanics, neurological therapy."
            }
        ],
        "roadmap": [
            {
                "phase": "Phase 1: High School / Matric Foundation",
                "duration": "Grades 9 - 10",
                "items": [
                    "Choose Science with Biology (mandatory prerequisite for FSc Pre-Medical).",
                    "Understand core biological cell processes, animal/plant physiology, and chemical bonding.",
                    "Maintain outstanding academic grades (>85%) for admission to top pre-medical colleges."
                ]
            },
            {
                "phase": "Phase 2: Intermediate / FSc Pre-Medical & MDCAT",
                "duration": "Grades 11 - 12",
                "items": [
                    "Study FSc Pre-Medical with meticulous attention to textbook lines (PMDC MDCAT syllabus).",
                    "Master Organic Chemistry reaction mechanisms and Human Physiology.",
                    "Enroll in focused MDCAT preparation sessions 3 months prior to testing.",
                    "Explore alternative high-value health careers: Pharm-D, DPT, BS Biotechnology, Biomedical Engineering."
                ]
            },
            {
                "phase": "Phase 3: Undergraduate Clinical & Academic Training",
                "duration": "Degree Years 1 - 5",
                "items": [
                    "Years 1-2: Master Pre-Clinical subjects (Anatomy, Physiology, Biochemistry).",
                    "Years 3-4: Clinical ward rotations, Pathology, Pharmacology, Forensic Medicine.",
                    "Year 5: Final professional examinations in Medicine, Surgery, Obstetrics & Gynecology.",
                    "House Job Year: Mandatory 1-year clinical residency in affiliated tertiary hospitals."
                ]
            },
            {
                "phase": "Phase 4: Licensing, Residency & Specialization",
                "duration": "Post-Graduation",
                "items": [
                    "Acquire permanent license from PMDC (Pakistan Medical and Dental Council).",
                    "Clear FCPS Part-1 (Fellow of College of Physicians and Surgeons) for specialty residency.",
                    "For international practice: Clear USMLE (USA), PLAB/UKMLA (UK), or AMC (Australia).",
                    "Target specializations: Cardiology, Neurological Surgery, Oncology, Radiology, Bioinformatics Research."
                ]
            }
        ],
        "top_careers": [
            "Physician / Specialist Doctor (MBBS / FCPS)",
            "Dental Surgeon (BDS)",
            "Clinical Pharmacist / Drug Regulatory Specialist",
            "Biomedical Technology Specialist",
            "Bioinformatics Researcher",
            "Clinical Laboratory Scientist"
        ],
        "key_skills": ["Clinical Diagnostics", "Patient Care & Empathy", "Biochemical Analysis", "Medical Ethics", "Critical Thinking", "Laboratory Instrumentation"]
    },

    "business_finance": {
        "id": "business_finance",
        "title": "Business, Finance & Fintech",
        "icon": "📈",
        "category": "Commerce, Management & Financial Technologies",
        "verified_authority": "Institute of Chartered Accountants of Pakistan (ICAP), ACCA Global, CFA Institute",
        "description": "Dynamic domain covering corporate strategy, financial modeling, chartered accountancy, quantitative trading, digital banking, and entrepreneurship.",
        "future_outlook": "Explosive growth in Fintech, algorithmic trading, corporate analytics, Big 4 auditing, and venture-funded startup scaling.",
        "salary_range": "Rs. 85,000 to Rs. 500,000+ / month (Managerial to Partner / Finance Director)",
        
        "student_easy_guide": {
            "headline": "How to Become a Chartered Accountant or Finance Director in 4 Simple Steps",
            "step_1_school": "In Matric (9th-10th), build strong command of Mathematics (percentages, ratios, algebra) and written English.",
            "step_2_college": "Enroll in I.Com, ICS, or FSc Pre-Engineering/Pre-Medical (all streams are eligible!). Score >=60% to register directly for CA without entry test.",
            "step_3_university": "Choose either: A) University degree (BBA / BS Accounting & Finance) at LUMS/IBA, OR B) Direct CA through ICAP (clear PRC and CAF stages).",
            "step_4_career": "Complete your 3.5-year mandatory audit firm Articleship (e.g. PwC, KPMG, EY, Deloitte), clear final exams, and graduate as an ACA / Chartered Accountant or CFA.",
            "pro_tip": "Scoring 60%+ in your Intermediate (FSc/I.Com) allows you to bypass the ICAP Qualifying Assessment Test (QAT) and start CA directly at the PRC level!",
            "mistakes_to_avoid": [
                "Assuming only commerce (I.Com) students can do CA or Business; science students often excel in quantitative finance.",
                "Failing to master Microsoft Excel and financial formulas early.",
                "Neglecting communication and executive presentation skills."
            ]
        },

        "verified_resources": [
            {
                "name": "ICAP Official Student Portal",
                "url": "https://icap.org.pk",
                "tag": "Chartered Accountancy",
                "desc": "Official registration guidelines, PRC and CAF exam curriculum, and approved audit training firms."
            },
            {
                "name": "ACCA Global Portal",
                "url": "https://www.accaglobal.com",
                "tag": "Global Qualification",
                "desc": "Global accounting qualification accepted across 180+ countries with flexible online exam modules."
            },
            {
                "name": "Corporate Finance Institute (CFI)",
                "url": "https://corporatefinanceinstitute.com",
                "tag": "Free Financial Modeling",
                "desc": "Free templates and tutorials on DCF modeling, balance sheets, and investment banking."
            }
        ],

        "matric_prerequisites": {
            "recommended_group": "Science or Arts with strong Mathematics and English",
            "key_subjects": ["Mathematics", "English", "General Science / Computer Studies"],
            "target_score": "70%+ with quantitative reasoning aptitude."
        },
        "intermediate_prerequisites": {
            "recommended_tracks": [
                "I.Com (Principles of Accounting, Commercial Geography, Economics)",
                "ICS (Computer Science, Mathematics, Statistics)",
                "FSc Pre-Engineering or Pre-Medical (100% eligible for all business/finance university degrees)"
            ],
            "entrance_tests": ["IBA Aptitude Test", "LUMS LCAT / SAT", "NUST NET (Business)", "NTS-NAT", "ICAP QAT (if <60%)"],
            "focus_areas": ["Business Mathematics & Statistics", "English Verbal & Analytical Comprehension", "Basic Microeconomics"]
        },
        "bachelor_degrees": [
            {
                "degree": "BBA (Bachelor of Business Administration)",
                "duration": "4 Years",
                "focus": "Strategic management, marketing, organizational behavior, consumer analytics, entrepreneurship."
            },
            {
                "degree": "BS Accounting & Finance (BSAF)",
                "duration": "4 Years",
                "focus": "Financial reporting, auditing, corporate taxation, portfolio management, cost accounting."
            },
            {
                "degree": "CA / ACCA (Professional Accountancy)",
                "duration": "3 - 5 Years (Including Articleship)",
                "focus": "International Financial Reporting Standards (IFRS), corporate law, advanced audit & tax."
            },
            {
                "degree": "BS Fintech / Financial Technology",
                "duration": "4 Years",
                "focus": "Blockchain technology, digital banking, quantitative trading, Python for finance, regulatory tech."
            },
            {
                "degree": "BS Business Analytics / Supply Chain",
                "duration": "4 Years",
                "focus": "Predictive business modeling, PowerBI/Tableau, logistics optimization, enterprise ERP systems."
            }
        ],
        "roadmap": [
            {
                "phase": "Phase 1: High School / Matric Foundation",
                "duration": "Grades 9 - 10",
                "items": [
                    "Strengthen practical mathematics (Percentages, Ratios, Basic Probability, Statistics).",
                    "Develop excellent spoken and written English communication skills.",
                    "Read business and financial news (Bloomberg, Financial Times, Profit by Pakistan Today)."
                ]
            },
            {
                "phase": "Phase 2: Intermediate / College Foundation",
                "duration": "Grades 11 - 12",
                "items": [
                    "Enroll in I.Com, ICS, or FSc Pre-Engineering/Pre-Medical.",
                    "Learn Excel fundamentals (spreadsheets, formulas, charting).",
                    "Prepare for premier business school entrance tests (IBA Karachi, LUMS, NUST-NBS, FAST).",
                    "Decide between university degree (BBA/BSAF) vs. professional qualification (CA/ACCA)."
                ]
            },
            {
                "phase": "Phase 3: University / Professional Qualifications",
                "duration": "Years 1 - 4",
                "items": [
                    "Master advanced Financial Modeling in Excel and business dashboards in PowerBI/Tableau.",
                    "Learn Python or SQL for financial data analysis.",
                    "Participate in national business plan competitions and case study challenges.",
                    "Complete summer corporate internships at multinational FMCGs, commercial banks, or Big 4 audit firms.",
                    "For CA/ACCA: Clear foundational stages (CAF/Skill modules) and begin 3-year mandatory articleship."
                ]
            },
            {
                "phase": "Phase 4: Corporate Leadership & Career Launch",
                "duration": "Early Career (0 - 3 Years)",
                "items": [
                    "Pursue CFA (Chartered Financial Analyst) Level 1 certification for investment banking / equity research.",
                    "Target roles: Financial Analyst, Investment Banker, Management Consultant, Brand Manager, Product Lead.",
                    "Build a professional personal brand on LinkedIn and network with corporate executives.",
                    "Plan for an international MBA (INSEAD, Harvard, LBS) after 3-5 years of industry experience."
                ]
            }
        ],
        "top_careers": [
            "Chartered Accountant / Certified Auditor (CA / ACCA)",
            "Financial Analyst / Investment Banker",
            "Fintech Product Specialist",
            "Management Consultant (Strategy / Operations)",
            "Supply Chain & Logistics Director",
            "Corporate Brand Manager"
        ],
        "key_skills": ["Financial Modeling (Excel)", "Corporate Taxation & Auditing", "PowerBI / Tableau", "SQL & Python for Finance", "Strategic Negotiation", "Business Communication"]
    },

    "arts_design": {
        "id": "arts_design",
        "title": "Creative Arts, Design & Architecture",
        "icon": "🎨",
        "category": "Creative Industries & Spatial Design",
        "verified_authority": "Pakistan Council of Architects & Town Planners (PCATP), Interaction Design Foundation",
        "description": "Creative and technical fields shaping human visual experiences, digital user interfaces, architecture, game environments, and multimedia storytelling.",
        "future_outlook": "Surging global demand for UI/UX product designers, 3D game artists, architectural visualizers, and brand identity directors.",
        "salary_range": "Rs. 75,000 to Rs. 380,000+ / month (Remote freelance designers often earn $2k - $8k+ / mo)",
        
        "student_easy_guide": {
            "headline": "How to Become a UI/UX Designer or Licensed Architect in 4 Simple Steps",
            "step_1_school": "In Matric (9th-10th), maintain a daily observational sketchbook. If aiming for Architecture, maintain strong Mathematics scores.",
            "step_2_college": "Choose FSc Pre-Engineering (for B.Arch Architecture) or ICS/FA (for UI/UX, Game Design, Graphic Arts). Prepare a creative drawing portfolio.",
            "step_3_university": "Enroll in a 4-Year Bachelor of Design (B.Des in UI/UX) or 5-Year PCATP-accredited B.Arch. Master Figma, Blender, and user research.",
            "step_4_career": "Publish comprehensive UX case studies on Behance and Dribbble. Apply for tech product design roles or register as a licensed Architect with PCATP.",
            "pro_tip": "In design, your portfolio is your degree! Tech companies hire UI/UX designers based on live case studies showing how you solved real user problems.",
            "mistakes_to_avoid": [
                "Focusing only on pretty graphics while ignoring usability and user research.",
                "Submitting artwork without explaining the creative thought process.",
                "Waiting until graduation to publish your work on Behance and Dribbble."
            ]
        },

        "verified_resources": [
            {
                "name": "Figma Official Learning Hub",
                "url": "https://help.figma.com",
                "tag": "UI/UX Software",
                "desc": "Free official tutorials on wireframing, interactive prototyping, and design systems in Figma."
            },
            {
                "name": "PCATP Official Portal",
                "url": "https://www.pcatp.org.pk",
                "tag": "Architecture Licensing",
                "desc": "Directory of accredited architecture colleges and license registration regulations in Pakistan."
            },
            {
                "name": "Behance & Dribbble",
                "url": "https://www.behance.net",
                "tag": "Design Portfolios",
                "desc": "The global hub for inspecting world-class product design and branding case studies."
            }
        ],

        "matric_prerequisites": {
            "recommended_group": "Any group with passion for sketching, geometry, visual creativity, or digital design",
            "key_subjects": ["Mathematics (for Architecture)", "English", "Arts / Drawing / Computer Studies"],
            "target_score": "65%+ with strong creative portfolio."
        },
        "intermediate_prerequisites": {
            "recommended_tracks": [
                "FSc Pre-Engineering (Required for Architecture / B.Arch)",
                "ICS (Ideal for UI/UX Design, Game Design, Digital Arts)",
                "FA / Humanities with Fine Arts / Graphic Design"
            ],
            "entrance_tests": ["NCA (National College of Arts) Entry Test", "NUST-SADA Architecture/Design Test", "Indus Valley (IVS) Studio Test"],
            "focus_areas": ["Observational Drawing & Sketching", "Perspective & Spatial Geometry", "Creative Portfolio Evaluation"]
        },
        "bachelor_degrees": [
            {
                "degree": "Bachelor of Design (B.Des) in UI/UX & Product Design",
                "duration": "4 Years",
                "focus": "User experience research, wireframing, interactive prototyping in Figma, design systems, usability testing."
            },
            {
                "degree": "B.Arch (Bachelor of Architecture)",
                "duration": "5 Years (PCATP Accredited)",
                "focus": "Architectural studio, building materials, sustainable urban design, structural mechanics, AutoCAD, Revit."
            },
            {
                "degree": "BS Game Design & 3D Animation",
                "duration": "4 Years",
                "focus": "3D modeling in Blender/Maya, game mechanics in Unity/Unreal Engine, character rigging, texturing."
            },
            {
                "degree": "Bachelor of Fine Arts (BFA) / Visual Communication",
                "duration": "4 Years",
                "focus": "Brand identity design, typography, digital illustration, motion graphics, advertising campaigns."
            }
        ],
        "roadmap": [
            {
                "phase": "Phase 1: High School / Matric Foundation",
                "duration": "Grades 9 - 10",
                "items": [
                    "Maintain a daily sketchbook for observational sketching, perspective, and color theory.",
                    "Explore digital graphics software: Adobe Photoshop, Illustrator, or free alternatives like Canva/Figma.",
                    "If planning for Architecture: Maintain strong mathematics scores in board examinations."
                ]
            },
            {
                "phase": "Phase 2: Intermediate / Studio Preparation",
                "duration": "Grades 11 - 12",
                "items": [
                    "Enroll in FSc Pre-Engineering (for Architecture) or ICS/FA (for Design/Media).",
                    "Prepare an active physical and digital design portfolio (10-15 pieces showing concept to final product).",
                    "Take preparatory studio classes for NCA, Indus Valley School (IVS), and NUST-SADA aptitude drawing tests.",
                    "Master basics of vector design and layout typography."
                ]
            },
            {
                "phase": "Phase 3: Undergraduate Design Studio Milestones",
                "duration": "Degree Years 1 - 4 (or 5 for B.Arch)",
                "items": [
                    "Year 1: Basic design principles, color theory, 2D/3D spatial composition, drawing studios.",
                    "Year 2: Master industry tools: Figma for UI/UX; Blender/Maya for 3D; AutoCAD & Revit for Architecture.",
                    "Year 3: Conduct real user research; build comprehensive UX case studies or architectural scale models.",
                    "Year 3 Summer: Secure design internships at tech startups, creative agencies, or architectural firms.",
                    "Year 4: Final Degree Thesis / Capstone Exhibition presented to industry jurors."
                ]
            },
            {
                "phase": "Phase 4: Creative Agency & Industry Launch",
                "duration": "Early Career (0 - 3 Years)",
                "items": [
                    "Publish a world-class online portfolio on Behance, Dribbble, or a personal domain.",
                    "For Architects: Register with the Pakistan Council of Architects and Town Planners (PCATP).",
                    "Target roles: Senior UI/UX Designer, Architectural Project Lead, 3D Game Artist, Creative Art Director.",
                    "Engage in international remote freelance design contracts on platforms like Upwork and Toptal."
                ]
            }
        ],
        "top_careers": [
            "UI / UX Product Designer",
            "Chartered Architect (B.Arch / PCATP)",
            "3D Animator & Game Asset Artist",
            "Visual Communication / Brand Director",
            "Interior & Spatial Designer",
            "Motion Graphics Designer"
        ],
        "key_skills": ["Figma / UI Prototyping", "AutoCAD / Revit (Architecture)", "Blender / 3D Modeling", "Adobe Creative Suite", "Design Thinking & User Empathy", "Visual Hierarchy"]
    },

    "law_social": {
        "id": "law_social",
        "title": "Social Sciences, Law & Public Administration",
        "icon": "⚖️",
        "category": "Law, Governance & Humanities",
        "verified_authority": "Pakistan Bar Council, Higher Education Commission (HEC), FPSC (CSS)",
        "description": "Essential societal disciplines dedicated to justice, legal advocacy, international diplomacy, civil service leadership, and human psychological well-being.",
        "future_outlook": "Consistent high prestige and stability in judicial advocacy, corporate legal counsel, foreign diplomatic service, and civil bureaucracy.",
        "salary_range": "Rs. 70,000 to Rs. 450,000+ / month (High Court Advocate / Corporate In-House Counsel / Civil Service Officer)",
        
        "student_easy_guide": {
            "headline": "How to Become an Advocate or Civil Services (CSS) Officer in 4 Simple Steps",
            "step_1_school": "In Matric (9th-10th), build a habit of reading national newspapers daily. Develop strong essay writing skills in English and Urdu.",
            "step_2_college": "Enroll in FA, ICS, or FSc Pre-Engineering/Pre-Medical. Prepare for and pass the mandatory HEC Law Admission Test (LAT) with >65 score.",
            "step_3_university": "Complete your 5-Year LLB (Honors) degree recognized by the Pakistan Bar Council. Participate actively in Moot Court competitions and law chamber internships.",
            "step_4_career": "Pass the Law-GAT to obtain your High Court Advocate License, OR appear in the competitive Civil Superior Services (CSS) examination to join prestigious administrative groups.",
            "pro_tip": "If you want to appear in CSS, studying an LLB or BS International Relations / Political Science provides substantial overlap with compulsory and optional exam papers!",
            "mistakes_to_avoid": [
                "Ignoring the HEC LAT registration deadlines (mandatory for admission to any recognized 5-year LLB program).",
                "Reading passively without practicing timed essay writing and critical argumentation.",
                "Neglecting current affairs and international geopolitical updates."
            ]
        },

        "verified_resources": [
            {
                "name": "HEC Law Admission Test (LAT) Portal",
                "url": "https://www.hec.gov.pk",
                "tag": "Mandatory Entry Exam",
                "desc": "Official HEC portal for LAT registration, test curriculum, and roll number slips."
            },
            {
                "name": "Federal Public Service Commission (FPSC CSS)",
                "url": "https://www.fpsc.gov.pk",
                "tag": "Civil Service Examination",
                "desc": "Official rules, syllabus, and past exam papers for the Civil Superior Services (CSS) examination."
            },
            {
                "name": "Pakistan Bar Council",
                "url": "https://pakistanbarcouncil.org",
                "tag": "Legal Accreditation",
                "desc": "Official legal education rules, recognized law colleges, and advocate licensing criteria."
            }
        ],

        "matric_prerequisites": {
            "recommended_group": "Arts, Science, or Humanities with strong linguistic and analytical reasoning",
            "key_subjects": ["English", "Urdu", "Social Studies / History", "Mathematics"],
            "target_score": "70%+ with critical reading habits."
        },
        "intermediate_prerequisites": {
            "recommended_tracks": [
                "FA / Humanities (Civics, Political Science, Psychology, English Literature)",
                "FSc Pre-Engineering, Pre-Medical, or ICS (Eligible for all Law & Social Science programs)"
            ],
            "entrance_tests": ["Law Admission Test (HEC LAT — Mandatory for LLB 5-Year)", "NUST NET (Social Sciences)", "QAU Entrance Test"],
            "focus_areas": ["English Essay Writing", "General Knowledge & Current Affairs", "Analytical Argumentation"]
        },
        "bachelor_degrees": [
            {
                "degree": "LLB (Bachelor of Laws - 5 Years)",
                "duration": "5 Years (Pakistan Bar Council Recognized)",
                "focus": "Constitutional law, criminal law, civil procedure, jurisprudence, corporate law, human rights."
            },
            {
                "degree": "BS International Relations (BSIR)",
                "duration": "4 Years",
                "focus": "Foreign policy, diplomacy, international organizations, global political economy, strategic conflict."
            },
            {
                "degree": "BS Clinical / Applied Psychology",
                "duration": "4 Years",
                "focus": "Psychological assessment, psychopathology, counseling techniques, cognitive science, statistical research."
            },
            {
                "degree": "BS Public Policy & Governance",
                "duration": "4 Years",
                "focus": "Public finance, policy analysis, administrative governance, civil service structures, economics."
            }
        ],
        "roadmap": [
            {
                "phase": "Phase 1: High School / Matric Foundation",
                "duration": "Grades 9 - 10",
                "items": [
                    "Cultivate voracious reading habits (newspapers, world history, constitutional basics).",
                    "Participate actively in speech competitions, debates, and Model United Nations (MUN).",
                    "Develop articulate written essay composition skills in both English and Urdu."
                ]
            },
            {
                "phase": "Phase 2: Intermediate & Law Admission Test (LAT)",
                "duration": "Grades 11 - 12",
                "items": [
                    "Complete FA, ICS, or FSc with focus on English and Social Sciences.",
                    "Prepare for and clear the HEC Law Admission Test (LAT) with a high score (>65).",
                    "Follow international geopolitical developments and judicial decisions.",
                    "Apply to premier law schools: LUMS Shaikh Ahmad Hassan School of Law, Punjab University Law College (PULC), Quaid-i-Azam University (QAU)."
                ]
            },
            {
                "phase": "Phase 3: Undergraduate Degree & Practical Advocacy",
                "duration": "Degree Years 1 - 5",
                "items": [
                    "Master legal research, statutory interpretation, and drafting legal briefs.",
                    "Participate in national and international Moot Court competitions (e.g. Jessup International Moot).",
                    "Complete legal apprenticeships at chambers of Senior Advocates of High Courts.",
                    "For Social Science students: Conduct quantitative field surveys and publish academic policy papers.",
                    "Begin comprehensive background study for Civil Superior Services (CSS / PMS) exams in 4th/5th year."
                ]
            },
            {
                "phase": "Phase 4: Bar Council Enrollment & Public Leadership",
                "duration": "Post-Graduation",
                "items": [
                    "Clear the Law Graduate Assessment Test (Law-GAT) and enroll as an Advocate with the Provincial Bar Council.",
                    "Appear in the Civil Superior Services (CSS) competitive examination for prestigious foreign, administrative, and police groups.",
                    "Target roles: High Court Advocate, Corporate In-House Legal Counsel, Foreign Service Diplomat, Clinical Psychologist.",
                    "Optionally pursue an LLM (Master of Laws) from renowned UK/US law schools for international arbitration."
                ]
            }
        ],
        "top_careers": [
            "High Court Advocate / Litigator",
            "Corporate Legal Counsel",
            "Civil Superior Services Officer (CSS / Foreign Service / Admin)",
            "Clinical Psychologist / Behavioral Therapist",
            "Policy Analyst / Think Tank Researcher",
            "Diplomatic Foreign Affairs Officer"
        ],
        "key_skills": ["Legal Research & Drafting", "Courtroom Advocacy & Oratory", "Constitutional Analysis", "Critical Essay Composition", "Geopolitical Intelligence", "Client Empathy"]
    }
}


def get_all_domains() -> list:
    """Return summary list of all domains."""
    return [
        {
            "id": d["id"],
            "title": d["title"],
            "icon": d["icon"],
            "category": d["category"],
            "description": d["description"],
            "future_outlook": d["future_outlook"],
            "verified_authority": d.get("verified_authority", ""),
            "salary_range": d.get("salary_range", ""),
            "top_careers_count": len(d["top_careers"]),
            "degrees_count": len(d["bachelor_degrees"])
        }
        for d in DOMAIN_KNOWLEDGE_BASE.values()
    ]


def get_domain_by_id(domain_id: str) -> dict:
    """Return full domain details and roadmap."""
    return DOMAIN_KNOWLEDGE_BASE.get(domain_id, {})
