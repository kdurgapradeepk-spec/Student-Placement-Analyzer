def analyze_student_profile(profile):
    """
    Analyzes student profile dictionary and yields:
    1. List of Strengths (text)
    2. List of Weaknesses (text)
    3. List of Actionable Recommendations (text)
    """
    strengths = []
    weaknesses = []
    recommendations = []
    
    # Extract variables
    cgpa = profile.get('CGPA', 7.0)
    tenth = profile.get('Tenth_Percentage', 70.0)
    twelfth = profile.get('Twelfth_Percentage', 70.0)
    backlogs = profile.get('Active_Backlogs', 0)
    
    dsa = profile.get('DSA_Problems', 0)
    coding_score = profile.get('Coding_Assessment_Score', 50.0)
    leetcode = profile.get('LeetCode_Rating', 1000)
    
    internships = profile.get('Internship_Count', 0)
    projects = profile.get('Project_Count', 0)
    hackathons = profile.get('Hackathon_Count', 0)
    certs = profile.get('Certification_Count', 0)
    
    comm = profile.get('Communication_Score', 5)
    teamwork = profile.get('Teamwork_Score', 5)
    leadership = profile.get('Leadership_Score', 5)
    
    attendance = profile.get('Attendance_Percentage', 80.0)
    club = profile.get('Club_Participation', 0)
    
    # ------------------ STRENGTHS ANALYSIS ------------------
    if cgpa >= 8.5:
        strengths.append("Excellent Academic Record (CGPA >= 8.5)")
    elif cgpa >= 7.5:
        strengths.append("Solid Academic Standing (CGPA >= 7.5)")
        
    if tenth >= 85 and twelfth >= 85:
        strengths.append("Consistent Pre-University Performance")
        
    if dsa >= 300:
        strengths.append(f"Strong Coding Foundation ({dsa} DSA Problems Solved)")
    elif dsa >= 150 and leetcode >= 1500:
        strengths.append("Active Problem Solver (Good LeetCode Standing)")
        
    if coding_score >= 80:
        strengths.append("Top-tier Coding Assessment Performance")
        
    if internships >= 1:
        strengths.append(f"Practical Exposure ({internships} Internship(s))")
        
    if projects >= 3:
        strengths.append(f"Diverse Project Portfolio ({projects} Projects)")
        
    if hackathons >= 2:
        strengths.append("Competitive Mindset (Multiple Hackathons)")
        
    if comm >= 8:
        strengths.append("Excellent Verbal & Written Communication")
        
    if leadership >= 7:
        strengths.append("Demonstrated Leadership Capabilities")
        
    if attendance >= 90 and backlogs == 0:
        strengths.append("High Discipline and Zero Active Backlogs")
        
    # Default strength if list is empty
    if not strengths:
        strengths.append("Motivated and Open to Skill Development")
        
    # ------------------ WEAKNESSES ANALYSIS ------------------
    if backlogs > 0:
        weaknesses.append(f"Active Academic Backlogs ({backlogs} backlogs)")
        
    if cgpa < 7.0:
        weaknesses.append("Below-average CGPA (< 7.0)")
        
    if dsa < 150:
        weaknesses.append("Insufficient DSA Practice (< 150 problems)")
        
    if coding_score < 60:
        weaknesses.append("Low Online Assessment Score (< 60)")
        
    if leetcode < 1300:
        weaknesses.append("Modest Coding Contest Profile (Low LeetCode)")
        
    if internships == 0:
        weaknesses.append("No Practical Industry Experience (0 Internships)")
        
    if projects < 2:
        weaknesses.append("Minimal Practical Project Exposure (< 2 projects)")
        
    if comm < 6:
        weaknesses.append("Communication Skills Need Improvement")
        
    if attendance < 75:
        weaknesses.append("Critical Low Attendance (< 75%)")
        
    if club == 0 and teamwork < 6:
        weaknesses.append("Limited Extracurricular Collaboration")
        
    # Default weakness if list is empty
    if not weaknesses:
        weaknesses.append("No critical profile bottlenecks identified")
        
    # ------------------ PERSONALIZED RECOMMENDATIONS ------------------
    if backlogs > 0:
        recommendations.append(
            "🔴 **Clear Backlogs Immediately**: Most campus recruiters enforce a strict zero active backlog policy. Focus on clearing the pending subjects."
        )
        
    if cgpa < 7.5:
        recommendations.append(
            "📈 **Improve Academic Standing**: Aim to raise your CGPA in future semesters. Prepare thoroughly for university examinations. A CGPA of 8.0+ opens 95% of job opportunities."
        )
        
    if dsa < 200:
        recommendations.append(
            f"💻 **Boost DSA Practice**: You've solved {dsa} problems. Focus on solving at least 150-200 more problems. Focus on dynamic programming, trees, and graphs."
        )
        
    if leetcode < 1400 and dsa >= 100:
        recommendations.append(
            "🏆 **Compete in Weekly Contests**: Participate in weekly LeetCode or Codeforces contests to build speed and learn to write code under a time limit."
        )
        
    if coding_score < 70:
        recommendations.append(
            "🧠 **Improve Online Assessment (OA) Skills**: Practice timed coding challenges. Learn to optimize time and space complexity, and solve previous company test papers."
        )
        
    if internships == 0:
        recommendations.append(
            "💼 **Gain Internship Experience**: Seek virtual internships, web developer roles, or work on open-source projects. Try platforms like Internshala, LinkedIn, or Wellfound."
        )
        
    if projects < 3:
        recommendations.append(
            "🛠️ **Build Capstone Projects**: Develop 2-3 significant, original projects (such as full-stack apps or machine learning tools) rather than basic tutorials. Host them on GitHub."
        )
        
    if hackathons == 0:
        recommendations.append(
            "🤝 **Participate in Hackathons**: Join hackathons (e.g. Devfolio, Smart India Hackathon). They help build teamwork, test execution speed, and enhance your resume."
        )
        
    if certs < 2:
        recommendations.append(
            "📜 **Earn Cloud/Tech Certifications**: Acquire specialized certifications (e.g., AWS Cloud Practitioner, Google Cloud, Azure Fundamentals, TensorFlow Developer, or Java SE) to validate your expertise."
        )
        
    if comm < 7:
        recommendations.append(
            "🗣️ **Refine Communication Skills**: Enhance your mock interview readiness. Join speech clubs (like Toastmasters), practice technical explanations aloud, and read more."
        )
        
    if attendance < 80:
        recommendations.append(
            f"📅 **Improve Class Attendance**: Your attendance is {attendance}%. Try to attend classes regularly to maintain good terms with faculty and avoid attendance penalties."
        )
        
    if club == 0:
        recommendations.append(
            "🏢 **Join College Clubs**: Become a member of college technical or management chapters (ACM, IEEE, GDSC). It builds teamwork and leadership presence."
        )
        
    # Generic positive feedback if no recommendations are triggered
    if not recommendations:
        recommendations.append(
            "🌟 **Keep Up the Excellent Work!**: Your profile is outstanding. Focus on reviewing system design, mock interview questions, and preparing for top-tier companies."
        )
        
    return strengths, weaknesses, recommendations
