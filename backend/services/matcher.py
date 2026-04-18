def compute_match(resume_skills, jd_skills):
    resume_set = set(resume_skills.lower().split(","))
    jd_set = set(jd_skills.lower().split(","))

    matched = resume_set & jd_set
    missing = jd_set - resume_set

    score = (len(matched) / len(jd_set)) * 100 if jd_set else 0

    return {
        "match_percentage": round(score, 2),
        "matched_skills": list(matched),
        "missing_skills": list(missing)
    }