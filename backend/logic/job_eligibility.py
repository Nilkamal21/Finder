def check_job_eligibility(user, opportunity):
    reasons = []
    rules = opportunity["eligibility"]

    # Education
    if user["education"] not in rules["education_levels"]:
        reasons.append("Education level not eligible")

    # Experience
    exp = user.get("experience_years", 0)
    if exp < rules["min_experience"] or exp > rules["max_experience"]:
        reasons.append("Experience not in required range")

    # Skills matching
    user_skills = set(user.get("skills", []))
    required_skills = set(rules["skills_required"])

    matched_skills = user_skills.intersection(required_skills)
    skill_match_ratio = len(matched_skills) / len(required_skills)

    if skill_match_ratio < 0.5:
        reasons.append("Required skills not sufficiently matched")

    # Work mode
    if not set(user.get("work_mode", [])).intersection(opportunity["work_mode"]):
        reasons.append("Work mode preference mismatch")

    eligible = len(reasons) == 0

    return eligible, reasons, skill_match_ratio
