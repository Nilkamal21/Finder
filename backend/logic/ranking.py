def calculate_priority(benefits, deadline_status, eligibility_reasons_count):
    score = 0

    # 1️⃣ Eligibility strength (max 40)
    eligibility_score = max(0, 40 - (eligibility_reasons_count * 10))
    score += eligibility_score

    # 2️⃣ Benefit value (max 30)
    amount = benefits.get("amount", 0)

    if amount >= 100000:
        score += 30
    elif amount >= 50000:
        score += 20
    elif amount > 0:
        score += 10

    # 3️⃣ Deadline urgency (max 30)
    urgency = deadline_status["urgency"]

    if urgency == "critical":
        score += 30
    elif urgency == "warning":
        score += 20
    elif urgency == "safe":
        score += 10

    return score
