def job_suitability_score(skill_match_ratio, experience_years):
    score = 0

    # Skills (max 60)
    score += int(skill_match_ratio * 60)

    # Experience alignment (max 40)
    if experience_years == 0:
        score += 30
    elif experience_years <= 2:
        score += 40
    else:
        score += 20

    if score >= 75:
        level = "High"
    elif score >= 50:
        level = "Medium"
    else:
        level = "Low"

    return score, level
