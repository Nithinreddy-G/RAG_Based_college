import os
import sys
from datetime import datetime, timezone

# Add parent directory to path so app modules can be imported
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.config.settings import settings
from app.config.database import SessionLocal, Base, engine
from app.models.user import User
from app.models.document import Document
from app.services.auth_service import auth_service
from app.rag.rag_pipeline import rag_pipeline

SAMPLE_DOCS = [
    {
        "filename": "library_rules_and_resources_2026.txt",
        "title": "Central Library Rules, Timings & Digital Resources 2026",
        "category": "Library",
        "department": "Library Services",
        "version": "2026.1",
        "content": """===================================================================
CENTRAL LIBRARY RULES, TIMINGS & DIGITAL RESOURCES POLICY 2026
===================================================================

1. LIBRARY WORKING HOURS & TIMINGS
- Regular Weekdays (Monday through Saturday): 8:00 AM to 11:00 PM.
- Sundays and Public Holidays: 9:00 AM to 5:00 PM.
- Examination Weeks: 24/7 Extended Reading Hall access with security and Wi-Fi.
- Digital Library & E-Resource Lab: 8:30 AM to 9:30 PM daily.

2. BOOK BORROWING & LOAN PRIVILEGES
- Undergraduate (B.Tech / BCA / BBA) Students: 4 books for a loan duration of 14 days.
- Postgraduate (M.Tech / MBA / MCA) Students: 6 books for a loan duration of 21 days.
- Research Scholars & Ph.D. Candidates: 8 books for 30 days.
- Renewal: Books can be renewed online once via the Library OPAC Portal if not on hold by another borrower.
- Overdue Fine: Rs 5 per day per book for the first 7 days, and Rs 10 per day per book thereafter.

3. DIGITAL RESOURCES & DATABASES
- Institutional Subscriptions: Full-text access to IEEE Xplore, ScienceDirect, ACM Digital Library, SpringerLink, Scopus, and J-GATE.
- Remote Access: Students can access e-journals from home using their college email credentials via the RemoteX Portal.
- Plagiarism Checking: Anti-plagiarism verification (Turnitin / DrillBit) is available at the Reference Desk for student research papers and project theses.

4. FACILITIES & SERVICES
- 60 High-Speed Computer Terminals in the E-Learning Lab with 1 Gbps LAN connectivity.
- Photocopying and High-Resolution Document Scanning available at Rs 1.00 per page.
- Discussion Rooms: 6 group study cubicles available on a 2-hour reservation basis via the Library Desk.
- Librarian Contact: Dr. S. Ramanathan, Chief Librarian (Email: library@college.edu, Phone: +91-9876543212, Library Block, 2nd Floor)."""
    },
    {
        "filename": "hostel_rules_and_fees_2026.txt",
        "title": "Hostel Rules and Fee Structure 2026",
        "category": "Hostel",
        "department": "Campus Life",
        "version": "2026.1",
        "content": """===================================================================
COLLEGE HOSTEL RULES, REGULATIONS & FEE STRUCTURE (ACADEMIC YEAR 2026-2027)
===================================================================

1. FEE STRUCTURE
The annual hostel fee structure for the academic session 2026-2027 is as follows:
- Single Occupancy Room (AC): Rs 65,000 per academic year.
- Double Occupancy Room (Non-AC): Rs 45,000 per academic year.
- Triple Occupancy Room (Non-AC): Rs 35,000 per academic year.
- Mandatory Mess & Food Service Charge: Rs 38,000 per year (covers breakfast, lunch, evening tea, and dinner).
- Refundable Hostel Caution Deposit: Rs 5,000 (payable one-time at admission).
- Total fee must be paid before July 15, 2026 through the online student portal.

2. CURFEW AND TIMINGS
- Main Hostel Gates close strictly at 9:30 PM on weekdays (Monday through Friday) and at 10:00 PM on weekends.
- Morning gates open at 6:00 AM.
- Late entries without a valid Warden-signed pass will result in a penalty of Rs 500 for the first offense and disciplinary action for repeat offenses.
- Night-outs require prior written guardian consent submitted via the student portal at least 24 hours in advance.

3. ROOM ALLOTMENT AND AMENITIES
- Allotment is done strictly on merit and distance criteria during first-year orientation.
- Each room is furnished with a study table, ergonomic chair, wardrobe, and single bed.
- High-speed campus Wi-Fi (up to 100 Mbps) is available in all hostel blocks 24/7.
- Laundry facility is operated on every floor from 7:00 AM to 9:00 PM (4 free washes per week).

4. CODE OF CONDUCT & DISCIPLINE
- Ragging in any form is strictly prohibited under zero-tolerance campus anti-ragging laws.
- Possession of electric heaters, induction stoves, or iron presses inside rooms is prohibited due to fire safety protocols.
- Quiet hours must be maintained from 11:00 PM to 6:00 AM daily.
- For emergency medical needs, the 24/7 Campus Health Center ambulance can be reached at extension 444 or phone +91-9876543210."""
    },
    {
        "filename": "undergraduate_admission_guidelines_2026.txt",
        "title": "Undergraduate Admission Guidelines & Eligibility 2026",
        "category": "Admissions",
        "department": "Academic Affairs",
        "version": "2026.1",
        "content": """===================================================================
UNDERGRADUATE ADMISSIONS GUIDELINES & ELIGIBILITY CRITERIA 2026
===================================================================

1. ELIGIBILITY CRITERIA
- Bachelor of Technology (B.Tech): Candidate must have passed 10+2 examination with Physics, Mathematics, and Chemistry/Computer Science with an aggregate of at least 60% marks (55% for reserved categories).
- Bachelor of Computer Applications (BCA): Minimum 55% in 10+2 with Mathematics or Computer Science as a compulsory subject.
- Bachelor of Business Administration (BBA): Minimum 50% in 10+2 from any recognized central or state education board.

2. APPLICATION PROCESS & DATES
- Online Application Window Opens: March 1, 2026.
- Application Deadline: June 20, 2026.
- College Entrance Test (CET) Date: July 5, 2026.
- Merit List & First Round Counseling: July 12 to July 18, 2026.
- Commencement of Classes: August 1, 2026.
- Application Fee: Rs 1,200 (non-refundable) payable via Net Banking, UPI, or Credit Card.

3. REQUIRED DOCUMENTS FOR VERIFICATION
- 10th and 12th Standard Mark Sheets and Passing Certificates.
- National or State Entrance Scorecard (JEE Main / College CET).
- Transfer Certificate (TC) and Migration Certificate from the previous institution.
- Category / Caste / EWS Certificate (if applicable).
- 5 Passport-size color photographs.
- Government-issued Identity Card (Aadhaar Card / Passport).

4. ANNUAL TUITION FEES
- B.Tech (Computer Science & AI / Data Science): Rs 1,60,000 per academic year.
- B.Tech (Electronics / Mechanical / Civil): Rs 1,20,000 per academic year.
- BCA: Rs 90,000 per academic year.
- BBA: Rs 85,000 per academic year.
- Examination and Library Fee: Rs 10,000 per academic year."""
    },
    {
        "filename": "examination_and_grading_policy_2026.txt",
        "title": "Academic Calendar and Examination Regulations 2026",
        "category": "Examinations",
        "department": "Examination Cell",
        "version": "2026.2",
        "content": """===================================================================
COLLEGE ACADEMIC CALENDAR, ATTENDANCE & EXAMINATION REGULATIONS 2026
===================================================================

1. ATTENDANCE REQUIREMENTS
- Minimum mandatory attendance requirement is 75% in each enrolled subject (lectures and practical lab sessions).
- Students with attendance between 65% and 74.9% may only be condoned on genuine medical grounds certified by the Campus Chief Medical Officer with formal Dean approval.
- Students with attendance below 65% are debarred from appearing in End-Semester Examinations and must repeat the course.

2. EXAMINATION DATES FOR 2026-2027
- Odd Semester Mid-Term Examinations: October 12, 2026 to October 19, 2026.
- Odd Semester Practical & Lab Vivas: November 24, 2026 to November 30, 2026.
- Odd Semester End-Term Examinations: December 7, 2026 to December 23, 2026.
- Winter Vacation: December 24, 2026 to January 10, 2027.
- Even Semester Mid-Term Examinations: March 15, 2027 to March 22, 2027.
- Even Semester End-Term Examinations: May 10, 2027 to May 28, 2027.

3. GRADING SCALE & CGPA COMPUTATION
The institute follows a standard 10-point relative grading scale:
- Grade 'O' (Outstanding): 10 Grade Points (Marks >= 90%)
- Grade 'A+' (Excellent): 9 Grade Points (Marks 80-89%)
- Grade 'A' (Very Good): 8 Grade Points (Marks 70-79%)
- Grade 'B+' (Good): 7 Grade Points (Marks 60-69%)
- Grade 'B' (Above Average): 6 Grade Points (Marks 50-59%)
- Grade 'C' (Pass): 5 Grade Points (Marks 40-49%)
- Grade 'F' (Fail): 0 Grade Points (Marks < 40%)

4. RE-EVALUATION AND SUPPLEMENTARY EXAMS
- Application for answer script re-evaluation must be submitted within 10 days of result publication with a fee of Rs 500 per paper.
- Supplementary / Backlog examinations are conducted in July every year prior to the commencement of the new academic session."""
    },
    {
        "filename": "scholarships_and_financial_aid_2026.txt",
        "title": "College Scholarships and Financial Aid Schemes 2026",
        "category": "Scholarships",
        "department": "Financial Aid",
        "version": "2026.1",
        "content": """===================================================================
COLLEGE SCHOLARSHIP SCHEMES & FINANCIAL AID GUIDELINES 2026
===================================================================

1. DEAN'S MERIT SCHOLARSHIP
- Awarded to the top 3 students in each academic department every year.
- Rank 1: 100% Tuition Fee Waiver.
- Rank 2: 75% Tuition Fee Waiver.
- Rank 3: 50% Tuition Fee Waiver.
- Criteria: Must maintain a minimum CGPA of 9.0 with no disciplinary infractions and no backlogs.

2. NEED-BASED FINANCIAL AID (MEANS SCHOLARSHIP)
- Available for students whose combined family annual income from all sources is less than Rs 3,50,000.
- Provides up to 60% concession on annual tuition fees.
- Required Proof: Certified Income Certificate issued by District Tehsildar / Sub-Divisional Magistrate, last 3 years ITR of parents, and bank statements.

3. SPORTS & EXTRA-CURRICULAR EXCELLENCE AWARD
- National Level Sports Participants / Medalists: 50% to 100% tuition waiver.
- State Level Medalists: 25% tuition waiver.
- Application must be submitted along with sports certificates verified by the Director of Physical Education.

4. ALUMNI ENDOWMENT SCHOLARSHIPS
- 20 annual grants of Rs 30,000 each awarded to deserving final-year engineering and management students for capstone project funding.
- Application Deadline for all scholarship categories: September 15, 2026.
- Submit applications via the Financial Aid Portal or at Office of Student Affairs, Block A, Room 104."""
    },
    {
        "filename": "campus_placement_and_internship_policy_2026.txt",
        "title": "Training & Placement Cell Policy 2026",
        "category": "Placements",
        "department": "Training & Placement Cell",
        "version": "2026.1",
        "content": """===================================================================
TRAINING & PLACEMENT CELL (TPC) POLICY & INTERNSHIP GUIDELINES 2026
===================================================================

1. ELIGIBILITY FOR CAMPUS PLACEMENTS
- Students must maintain a minimum cumulative CGPA of 6.5 (or higher as specified by individual recruiting companies).
- No active/un-cleared backlogs at the time of company registration.
- Minimum 80% attendance in all mandatory placement training modules, aptitude sessions, and mock interviews.

2. ONE-STUDENT-ONE-JOB POLICY
- Once a student secures a job offer with an annual CTC (Cost to Company) of Rs 6.0 LPA or higher (Tier-1 Dream Offer), they are deemed placed and cannot participate in subsequent campus drives.
- Exception: A student holding a standard offer (< Rs 6.0 LPA) may participate in Super Dream category companies offering CTC >= Rs 12.0 LPA.

3. SUMMER INTERNSHIPS
- Mandatory 8-week summer internship at the end of the 6th semester for B.Tech and 4th semester for BCA/BBA.
- Students must submit their Internship Completion Certificate and project report signed by their industry mentor within two weeks of semester reopening.
- Highest on-campus placement package achieved in 2025-2026: Rs 44.5 LPA.
- Average campus placement package across departments: Rs 8.2 LPA.
- Major recruiting partners: Google, Microsoft, Amazon, Infosys, TCS, Cognizant, Deloitte, L&T, and HDFC Bank.

4. CONTACT & PLACEMENT OFFICE
- Location: Placement & Career Hub, Ground Floor, Technology Tower.
- Head of Placements: Prof. Rajesh Verma (Email: placements@college.edu, Phone: +91-9876543211)."""
    },
    {
        "filename": "academic_courses_and_curriculum_2026.txt",
        "title": "Academic Programs & Course Curriculum Guidelines 2026",
        "category": "Courses",
        "department": "Academic Affairs",
        "version": "2026.1",
        "content": """===================================================================
ACADEMIC PROGRAMS, CREDIT SYSTEM & COURSE CURRICULUM GUIDELINES
===================================================================

1. DEGREE PROGRAMS OFFERED
- B.Tech in Computer Science & Engineering (Specializations: Artificial Intelligence, Cyber Security, Cloud Computing). Total Credits: 160.
- B.Tech in Electronics & Communication Engineering (Specializations: VLSI, IoT, Embedded Systems). Total Credits: 160.
- Bachelor of Computer Applications (BCA): 3-Year Degree. Total Credits: 120.
- Bachelor of Business Administration (BBA): 3-Year Degree with Marketing & Finance tracks. Total Credits: 120.

2. CHOICE BASED CREDIT SYSTEM (CBCS)
- Core Courses: 60% of total degree credits.
- Departmental Electives: 20% of degree credits.
- Open Electives (Interdisciplinary Humanities / Management): 10% of degree credits.
- Major Capstone Project & Internship: 10% of degree credits.
- Minimum Passing Grade: Grade 'C' (5.0 Grade Points) in all theory and practical courses."""
    },
    {
        "filename": "college_events_and_student_clubs_2026.txt",
        "title": "College Events, Cultural Festivals & Student Clubs 2026",
        "category": "Events",
        "department": "Student Welfare",
        "version": "2026.1",
        "content": """===================================================================
COLLEGE ANNUAL FESTIVALS, SPORTS & STUDENT CLUBS POLICY 2026
===================================================================

1. MAJOR ANNUAL CAMPUS EVENTS
- 'AURA 2026' — Annual International Cultural Festival: Conducted in February every year featuring music, dance, theatre, and celebrity concerts.
- 'TECHNOVATION 2026' — Annual National Technical Symposium & 36-Hour Hackathon: Conducted in October with cash prizes up to Rs 2,50,000.
- 'SPORTS OLYMPIAD 2026' — Inter-College Sports Championship: Conducted in January featuring Cricket, Football, Basketball, Badminton, and Table Tennis.

2. STUDENT CLUBS & CHAPTERS
- Coding & AI Club (Google Developer Student Club, ACM Student Chapter).
- Robotics & Drone Automation Club.
- Literary & Debate Society (Orators Club).
- Music, Dance & Drama Society ('Tarang').
- Rotaract & National Service Scheme (NSS) Community Volunteering Cell."""
    }
]

def seed_all():
    print("==================================================")
    print("  SEEDING RAG-BASED COLLEGE INFORMATION ASSISTANT ")
    print("==================================================")

    # 1. Initialize DB tables
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    os.makedirs(settings.CHROMA_PERSIST_DIRECTORY, exist_ok=True)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        # 2. Seed Admin User
        admin_email = settings.ADMIN_EMAIL.strip().lower()
        admin = db.query(User).filter(User.email == admin_email).first()
        if not admin:
            admin = User(
                name="System Administrator",
                email=admin_email,
                passwordHash=auth_service.get_password_hash(settings.ADMIN_PASSWORD),
                role="admin",
                createdAt=datetime.now(timezone.utc)
            )
            db.add(admin)
            db.commit()
            db.refresh(admin)
            print(f"[+] Admin account created: {admin_email}")
        else:
            print(f"[*] Admin account ready: {admin_email}")

        # 3. Seed Student User
        student_email = settings.STUDENT_EMAIL.strip().lower()
        student = db.query(User).filter(User.email == student_email).first()
        if not student:
            student = User(
                name="Alex Johnson",
                email=student_email,
                passwordHash=auth_service.get_password_hash(settings.STUDENT_PASSWORD),
                role="student",
                createdAt=datetime.now(timezone.utc)
            )
            db.add(student)
            db.commit()
            db.refresh(student)
            print(f"[+] Student account created: {student_email}")
        else:
            print(f"[*] Student account ready: {student_email}")

        # 4. Seed College Knowledge Base Documents & Ingest into RAG Pipeline
        for doc_info in SAMPLE_DOCS:
            existing_doc = db.query(Document).filter(Document.originalName == doc_info["title"]).first()
            if not existing_doc:
                file_path = os.path.join(settings.UPLOAD_DIR, doc_info["filename"])
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(doc_info["content"].strip())

                file_size = os.path.getsize(file_path)
                new_doc = Document(
                    filename=doc_info["filename"],
                    originalName=doc_info["title"],
                    category=doc_info["category"],
                    department=doc_info["department"],
                    version=doc_info["version"],
                    uploadedBy=admin.id,
                    filePath=file_path,
                    fileSize=file_size,
                    processingStatus="UPLOADED"
                )
                db.add(new_doc)
                db.commit()
                db.refresh(new_doc)

                # Run RAG ingestion (extraction, chunking, embedding, vector store indexing)
                print(f"[>] Ingesting & indexing document: {doc_info['title']}...")
                success = rag_pipeline.process_document(
                    document_id=new_doc.id,
                    file_path=file_path,
                    category=new_doc.category,
                    department=new_doc.department,
                    original_name=new_doc.originalName,
                    db=db
                )
                if success:
                    print(f"[+] Successfully indexed: {doc_info['title']} ({new_doc.chunkCount} chunks)")
                else:
                    print(f"[-] Failed to index: {doc_info['title']}")
            else:
                print(f"[*] Document already indexed: {doc_info['title']}")

        print("==================================================")
        print("  SEEDING COMPLETE! KNOWLEDGE BASE FULLY LOADED.  ")
        print("==================================================")

    except Exception as e:
        print(f"[!] Error during seeding: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_all()
