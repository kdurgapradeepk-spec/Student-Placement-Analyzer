import pandas as pd
import numpy as np
import os

def generate_dataset(n_records=5000, output_path="placement_dataset.csv"):
    print(f"Generating synthetic dataset with {n_records} records...")
    
    # Set random seed for reproducibility
    np.random.seed(42)
    
    # 1. Academic Features
    # CGPA normally distributed around 7.5, standard deviation 1.1, clipped between 5.0 and 10.0
    cgpa = np.random.normal(7.5, 1.1, n_records)
    cgpa = np.clip(cgpa, 5.0, 10.0)
    
    # Tenth Percentage (50-100) - correlated with CGPA
    tenth = cgpa * 8.5 + np.random.normal(12, 6, n_records)
    tenth = np.clip(tenth, 50.0, 100.0)
    
    # Twelfth Percentage (50-100) - correlated with tenth and CGPA
    twelfth = 0.4 * tenth + cgpa * 5.0 + np.random.normal(8, 6, n_records)
    twelfth = np.clip(twelfth, 50.0, 100.0)
    
    # Active Backlogs (0-5) - higher chance for lower CGPA
    backlog_probs = np.clip(1.0 - (cgpa - 5.0) / 4.0, 0.0, 0.9)
    active_backlogs = []
    for p in backlog_probs:
        weights = [1 - p, p * 0.5, p * 0.3, p * 0.12, p * 0.06, p * 0.02]
        weights = np.array(weights) / np.sum(weights)
        active_backlogs.append(np.random.choice([0, 1, 2, 3, 4, 5], p=weights))
    active_backlogs = np.array(active_backlogs)
    
    # 2. Technical Features
    # DSA Problems Solved (0-500)
    dsa_problems = np.random.randint(0, 501, n_records)
    
    # Coding Assessment Score (20-100) - correlated with CGPA and DSA
    coding_score = 30 + (cgpa - 5.0) * 7.5 + (dsa_problems / 500.0) * 25.0 + np.random.normal(0, 8, n_records)
    coding_score = np.clip(coding_score, 20.0, 100.0)
    
    # LeetCode Rating (800-2200) - correlated with DSA problems and coding score
    leetcode_rating = 800 + (dsa_problems / 500.0) * 1000 + (coding_score / 100.0) * 350 + np.random.normal(0, 100, n_records)
    leetcode_rating = np.clip(leetcode_rating, 800.0, 2200.0)
    
    # 3. Experience Features
    # Internship Count (0-4) - higher chance for higher CGPA and DSA problems
    internship_probs = np.clip((cgpa - 6.0) / 4.0 + (dsa_problems / 500.0) * 0.5, 0.0, 1.0)
    internship_count = []
    for p in internship_probs:
        weights = [1.0, p, p * 0.5, p * 0.2, p * 0.05]
        weights = np.array(weights) / np.sum(weights)
        internship_count.append(np.random.choice([0, 1, 2, 3, 4], p=weights))
    internship_count = np.array(internship_count)
    
    # Project Count (0-10)
    project_count = np.random.randint(0, 11, n_records)
    
    # Hackathon Count (0-8)
    hackathon_count = np.random.choice(range(9), size=n_records, p=[0.35, 0.25, 0.18, 0.10, 0.06, 0.03, 0.015, 0.01, 0.005])
    
    # Certification Count (0-15)
    certification_count = np.random.randint(0, 16, n_records)
    
    # 4. Soft Skills (1-10)
    communication = np.random.randint(1, 11, n_records)
    teamwork = np.random.randint(1, 11, n_records)
    leadership = np.random.randint(1, 11, n_records)
    
    # 5. Engagement Features
    # Attendance Percentage (60-100)
    attendance = np.random.uniform(60.0, 100.0, n_records)
    
    # Club Participation (0 or 1) - correlated with soft skills
    club_probs = np.clip((communication + teamwork) / 20.0, 0.1, 0.9)
    club_participation = np.array([np.random.choice([0, 1], p=[1-p, p]) for p in club_probs])
    
    # Assemble into DataFrame
    df = pd.DataFrame({
        'CGPA': np.round(cgpa, 2),
        'Tenth_Percentage': np.round(tenth, 2),
        'Twelfth_Percentage': np.round(twelfth, 2),
        'Active_Backlogs': active_backlogs.astype(int),
        'DSA_Problems': dsa_problems.astype(int),
        'Coding_Assessment_Score': np.round(coding_score, 1),
        'LeetCode_Rating': np.round(leetcode_rating, 0).astype(int),
        'Internship_Count': internship_count.astype(int),
        'Project_Count': project_count.astype(int),
        'Hackathon_Count': hackathon_count.astype(int),
        'Certification_Count': certification_count.astype(int),
        'Communication_Score': communication.astype(int),
        'Teamwork_Score': teamwork.astype(int),
        'Leadership_Score': leadership.astype(int),
        'Attendance_Percentage': np.round(attendance, 2),
        'Club_Participation': club_participation.astype(int)
    })
    
    # Weighted Score Formula
    score = (
        (df['CGPA'] * 10) +
        (df['DSA_Problems'] * 0.08) +
        (df['Coding_Assessment_Score'] * 0.5) +
        (df['LeetCode_Rating'] * 0.03) +
        (df['Internship_Count'] * 15) +
        (df['Project_Count'] * 5) +
        (df['Hackathon_Count'] * 4) +
        (df['Certification_Count'] * 2) +
        (df['Communication_Score'] * 5) +
        (df['Teamwork_Score'] * 3) +
        (df['Leadership_Score'] * 3) +
        (df['Attendance_Percentage'] * 0.2) +
        (df['Club_Participation'] * 5) -
        (df['Active_Backlogs'] * 20)
    )
    
    # Add small random noise to prevent a perfect decision boundary
    noise = np.random.normal(0, 15, size=n_records)
    score_with_noise = score + noise
    
    # Determine the threshold to ensure ~65% placed and ~35% not placed
    # This means the threshold is at the 35th percentile of the score distribution
    threshold = np.percentile(score_with_noise, 35)
    
    # Target classes: 0 = Not Placed, 1 = Placed
    df['Placement_Status'] = (score_with_noise >= threshold).astype(int)
    
    # Display details
    placed_count = df['Placement_Status'].sum()
    print(f"Dataset generated successfully.")
    print(f"Total Records: {len(df)}")
    print(f"Placed Students: {placed_count} ({placed_count / n_records * 100:.2f}%)")
    print(f"Not Placed Students: {n_records - placed_count} ({(n_records - placed_count) / n_records * 100:.2f}%)")
    
    # Save file
    df.to_csv(output_path, index=False)
    print(f"Saved to {output_path}")

if __name__ == "__main__":
    generate_dataset()
