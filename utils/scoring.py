def calculate_readiness_score(cgpa, dsa_problems, coding_score, internship_count, project_count, communication_score, certification_count):
    """
    Calculates a career readiness score out of 100 using normalized weights:
    - CGPA: 15%
    - DSA Problems: 20%
    - Coding Assessment: 15%
    - Internships: 20%
    - Projects: 10%
    - Communication: 10%
    - Certifications: 10%
    """
    # 1. Normalize values between 0.0 and 1.0 based on their valid ranges
    cgpa_norm = max(0.0, min(1.0, (cgpa - 5.0) / 5.0))
    dsa_norm = max(0.0, min(1.0, dsa_problems / 500.0))
    coding_norm = max(0.0, min(1.0, (coding_score - 20.0) / 80.0))
    internship_norm = max(0.0, min(1.0, internship_count / 4.0))
    project_norm = max(0.0, min(1.0, project_count / 10.0))
    communication_norm = max(0.0, min(1.0, (communication_score - 1.0) / 9.0))
    cert_norm = max(0.0, min(1.0, certification_count / 15.0))
    
    # 2. Compute weighted score
    score = (
        (cgpa_norm * 0.15) +
        (dsa_norm * 0.20) +
        (coding_norm * 0.15) +
        (internship_norm * 0.20) +
        (project_norm * 0.10) +
        (communication_norm * 0.10) +
        (cert_norm * 0.10)
    ) * 100.0
    
    score = round(score, 1)
    
    # 3. Categorize readiness
    if score <= 40.0:
        category = "Beginner"
        color = "#EF4444"  # Red
        desc = "Just starting your career preparation. Focus on building strong core academic and coding fundamentals."
    elif score <= 60.0:
        category = "Developing"
        color = "#F59E0B"  # Yellow/Orange
        desc = "Good foundations, but needs more hands-on coding practice and small projects to showcase practical skills."
    elif score <= 80.0:
        category = "Industry Ready"
        color = "#3B82F6"  # Blue
        desc = "Ready for basic industry requirements. Strengthen coding speed, review soft skills, and complete a high-quality internship."
    else:
        category = "Highly Competitive"
        color = "#10B981"  # Emerald Green
        desc = "Exceptional profile with strong academic, technical, and experience highlights. Ready for top tier job placements."
        
    return {
        "score": score,
        "category": category,
        "color": color,
        "description": desc
    }
