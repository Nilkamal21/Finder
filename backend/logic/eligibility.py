def check_scheme_eligibility(user, scheme):
    reasons = []
    rules = scheme["eligibility"]

    age = user.get("age")
    income = user.get("income")
    category = user.get("category")
    state = user.get("state")

    # Age check
    if "min_age" in rules:
        if age is None or age < rules["min_age"]:
            reasons.append("Age is below minimum requirement")

    if "max_age" in rules:
        if age is None or age > rules["max_age"]:
            reasons.append("Age exceeds maximum limit")

    # Income check
    if "max_family_income" in rules:
        if income is None or income > rules["max_family_income"]:
            reasons.append("Family income exceeds allowed limit")

    # Category check
    if "categories" in rules:
        if category not in rules["categories"]:
            reasons.append("Category not eligible")

    # State check
    if scheme["state"] != "ALL":
        if state != scheme["state"]:
            reasons.append("Scheme not applicable in your state")

    eligible = len(reasons) == 0
    return eligible, reasons
def check_scholarship_eligibility(user, scholarship):
    reasons = []
    rules = scholarship["eligibility"]

    if user.get("education") != rules["education_level"]:
        reasons.append("Education level does not match")

    if user.get("marks", 0) < rules["min_marks_percentage"]:
        reasons.append("Marks below minimum requirement")

    if user.get("income", float("inf")) > rules["max_family_income"]:
        reasons.append("Family income exceeds allowed limit")

    if user.get("category") not in rules["categories"]:
        reasons.append("Category not eligible")

    if scholarship["state"] != "ALL" and user.get("state") != scholarship["state"]:
        reasons.append("Scholarship not applicable in your state")

    eligible = len(reasons) == 0
    return eligible, reasons
