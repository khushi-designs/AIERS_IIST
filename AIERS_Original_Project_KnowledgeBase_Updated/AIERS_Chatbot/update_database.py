import sqlite3
import shutil
from pathlib import Path
from datetime import datetime

folder = Path(__file__).parent
db_path = folder / "college.db"

college_data = [
    {
        "category": "admission",
        "question": "What is the admission process?",
        "answer": "IIST B.Tech admissions are conducted through Madhya Pradesh DTE online counselling. The process includes JEE Main-based counselling and other rounds such as qualifying examination and College Level Counselling (CLC), subject to current government rules and seat availability. Visit https://iist.indoreinstitute.com/iist/admission-process/ for details.",
        "keywords": "admission, apply, application, admission process, btech admission, how to join, dte, counselling, clc, jee"
    },
    {
        "category": "eligibility",
        "question": "What is the eligibility for B.Tech admission?",
        "answer": "According to IIST's published admission FAQ, candidates should have passed Class 12 with Physics and Mathematics as compulsory subjects and secured at least 45% marks in PCM (40% for SC/ST/OBC categories). A valid JEE score is also mentioned. Confirm the current eligibility rules through MP DTE counselling.",
        "keywords": "eligibility, qualification, 12th, percentage, marks, pcm, physics, mathematics, jee, criteria, admission"
    },
    {
        "category": "admission",
        "question": "Which documents are required for admission?",
        "answer": "IIST's FAQ lists documents such as Class 10 and 12 marksheets, JEE scorecard if applicable, college leaving certificate, Aadhaar card, Samagra ID, migration certificate, transfer certificate, domicile certificate, income certificate, caste certificate if applicable, and passport-size photographs. Requirements may vary by candidate.",
        "keywords": "documents, admission documents, certificates, marksheet, aadhaar, domicile, migration, transfer certificate, tc, jee scorecard"
    },
    {
        "category": "fees",
        "question": "What is the fee structure?",
        "answer": "Its fee structure is approved by the Admission and Fee Regulatory Committee (AFRC), Government of Madhya Pradesh. Merit-based fee benefits may be available according to JEE percentile and Class 12 PCM marks. The exact current fee amount should be confirmed with the admission office. Website: https://indoreinstitute.com/admission/ Contact: 8224071000 or 8224072000.",
        "keywords": "fee, fees, fee structure, tuition fee, college fees, btech fees, annual fee, semester fee, payment, cost, charges, kitna paisa, kharcha"
    },
    {
        "category": "scholarship",
        "question": "How are merit scholarships decided?",
        "answer": "IIST mentions merit-based fee benefits based on JEE Main percentile and Class 12 PCM percentage. The applicable benefit and eligibility should be confirmed with the admission office for the current admission session.",
        "keywords": "merit scholarship, merit, scholarship criteria, jee percentile, pcm percentage, fee benefit, fee concession"
    },
    {
        "category": "scholarship",
        "question": "Are government scholarships available?",
        "answer": "IIST's scholarship information mentions Madhya Pradesh government scholarships for eligible SC, ST and OBC students. It also lists AICTE and university scholarship schemes. Availability depends on the scheme's current eligibility rules. Website: https://iist.indoreinstitute.com/iist/scholarship/",
        "keywords": "government scholarship, scholarship, sc, st, obc, mp scholarship, aicte, university scholarship, reserved category"
    },
    {
        "category": "scholarship",
        "question": "What scholarship options are available for general category students?",
        "answer": "IIST's FAQ mentions that eligible general-category students may apply for EWS and Tuition Fee Waiver (TFW) schemes through DTE counselling, subject to applicable eligibility rules. Contact the admission office for current details.",
        "keywords": "general category, ews, tfw, tuition fee waiver, fee waiver, scholarship, financial support"
    },
    {
        "category": "courses",
        "question": "how many courses does IIST offers ?",
        "answer": "Artificial Intelligence and Machine Learning (AIML), DATA SCIENCE(DS), ROBOTICS AND ARTIFICAL INTELLIGENCE(RAI), COMPUTER SCIENCE & ENGINEERING(CSE), INFORMATION TECHNOLOGY(IT), ELECTRONIS(ECS & ECS), CIIVIL, MECHANICAL-along with M.E/M.Tech.\nAnd both pharmacy and management are offered on the same campus.\n admission page for the latest programme information: https://indoreinstitute.com/admission/",
        "keywords": "aiml, ai ml, artificial intelligence, machine learning, ai, ml, btech aiml, courses,        artificial intelligence and machine learning ,aiml, data science,ds, robotics and artificial intelligence,rai, computer science & engineering,cse, information technology,it, electronis,ecs,  ecs, ciivil, mechanical"
    },
    {
        "category": "admission",
        "question": "Can I get admission if I missed JEE?",
        "answer": "if seats remain vacant, MP DTE may announce Class 12-based qualifying examination rounds and College Level Counselling (CLC), subject to government rules and seat availability. Check the latest MP DTE admission notifications.",
        "keywords": "missed jee, no jee, without jee, class 12 admission, qualifying examination, clc, counselling"
    },
    {
        "category": "hostel",
        "question": "Is hostel facility available?",
        "answer": "Yes. Separate on-campus hostels for boys and girls. Listed facilities include Wi-Fi, laundry, medical support, ambulance facility, CCTV security, power backup, hot water and furnished rooms with attached bathrooms. Contact the college for current hostel fees and availability.",
        "keywords": "hostel, accommodation, rooms, boys hostel, girls hostel, mess, food, laundry, hostel facility, hostel fee"
    },
    {
        "category": "transport",
        "question": "Is transport facility available?",
        "answer": "Yes. IIST provides college bus facilities on selected routes across Indore, Mhow, Dhar, Pithampur and Dewas. Contact the college to confirm current routes, timings and transport charges.",
        "keywords": "bus, transport, college bus, transportation, bus facility, mhow, dhar, pithampur, dewas, route"
    },
    {
        "category": "facilities",
        "question": "What facilities are available on campus?",
        "answer": "IIST's published campus information mentions laboratories, smart classrooms, a central library, e-library access, auditoriums and a canteen. The institute also describes a campus with academic and extracurricular facilities. Visit the official website for details.",
        "keywords": "facilities, infrastructure, campus, library, laboratory, labs, smart classroom, auditorium, canteen, sports"
    },
    {
        "category": "placement",
        "question": "Does the college provide placement support?",
        "answer": "IIST describes placement support through its Career Development Cell. Its published FAQ reports placement figures and a highest package, but these figures can vary by year, branch and student eligibility. Contact the institute for the latest batch-wise placement report.",
        "keywords": "placement, placements, job, jobs, package, salary, career, recruitment, companies, career development cell"
    },
    {
        "category": "transport",
        "question": "Which cities have college bus routes?",
        "answer": "According to IIST's FAQ, college buses operate on selected routes across Indore, Mhow, Dhar, Pithampur and Dewas. Route availability and timings should be confirmed with the transport office.",
        "keywords": "bus routes, bus stops, indore, mhow, dhar, pithampur, dewas, transport route"
    },
    {
        "category": "facilities",
        "question": "What extracurricular activities are available?",
        "answer": "IIST's website mentions student activities and clubs in areas such as AI, robotics, drones, photography, trekking, dance, music and NSS. Activities and club availability may vary.",
        "keywords": "extracurricular, activities, clubs, student clubs, ai club, robotics, photography, dance, music, nss"
    },
    {
        "category": "scholarship",
        "question": "Can students get an education loan?",
        "answer": " Education loans are available through nationalised banks and that the institute provides guidance for the application process, subject to bank rules. Contact the admission office for assistance.",
        "keywords": "education loan, bank loan, study loan, student loan, hostel loan, financial assistance"
    },
    {
            "category": "attendance",
            "question": "what is attendance citeria?",
            "answer": "The attendance rule is a minimum of 75% attendance in each semester to stay eligibla for exams.",
            "keywords": "attendance"
   }
]

# Back up only a database that already contains information.
backup_name = None
if db_path.exists() and db_path.stat().st_size > 0:
    try:
        with sqlite3.connect(db_path) as old_connection:
            table_exists = old_connection.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='information'"
            ).fetchone()
            has_existing_rows = bool(table_exists and old_connection.execute(
                "SELECT 1 FROM information LIMIT 1"
            ).fetchone())
        if has_existing_rows:
            backup_name = "college_backup_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".db"
            backup_path = folder / backup_name
            shutil.copy2(db_path, backup_path)
            print("Database backup created:", backup_name)
    except sqlite3.DatabaseError:
        raise Exception("The existing college.db is not a valid SQLite database.")

# Create the expected table for a fresh project folder.
with sqlite3.connect(db_path) as connection:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS information (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            question TEXT NOT NULL UNIQUE,
            answer TEXT NOT NULL,
            keywords TEXT
        )
    """)
    connection.commit()

with sqlite3.connect(db_path) as connection:
    cursor = connection.cursor()
    cursor.execute("PRAGMA table_info(information)")
    columns = [column[1] for column in cursor.fetchall()]
    required_columns = ["id", "category", "question", "answer", "keywords"]
    if not all(column in columns for column in required_columns):
        raise Exception("The information table has an unexpected structure.")

    updated_count = 0
    added_count = 0

    for item in college_data:
        cursor.execute(
            """SELECT id FROM information
               WHERE LOWER(TRIM(question)) = LOWER(TRIM(?)) LIMIT 1""",
            (item["question"],)
        )
        existing = cursor.fetchone()

        if existing:
            cursor.execute(
                """UPDATE information SET category = ?, answer = ?, keywords = ?
                   WHERE id = ?""",
                (item["category"], item["answer"], item["keywords"], existing[0])
            )
            updated_count += 1
        else:
            cursor.execute(
                """INSERT INTO information (category, question, answer, keywords)
                   VALUES (?, ?, ?, ?)""",
                (item["category"], item["question"], item["answer"], item["keywords"])
            )
            added_count += 1

    connection.commit()
    cursor.execute("SELECT COUNT(*) FROM information")
    total_count = cursor.fetchone()[0]

print("\\nDATABASE UPDATE SUCCESSFUL!")
print("Existing entries updated:", updated_count)
print("New entries added:", added_count)
print("Total database entries:", total_count)
if backup_name:
    print("Backup saved as:", backup_name)
