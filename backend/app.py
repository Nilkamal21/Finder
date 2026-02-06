from flask import Flask, request, jsonify
import json
from flask_cors import CORS

# ---- Core logic imports ----
from logic.eligibility import (
    check_scheme_eligibility,
    check_scholarship_eligibility
)
from logic.deadlines import deadline_status
from logic.documents import document_readiness
from logic.ranking import calculate_priority

from logic.job_eligibility import check_job_eligibility
from logic.job_scoring import job_suitability_score

app = Flask(__name__)
CORS(app)



@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Unified Opportunity & Eligibility Backend is running"
    })


@app.route("/check", methods=["POST"])
def check_eligibility():
    user = request.json or {}

    # ---------- LOAD DATA ----------
    with open("data/schemes.json") as f:
        schemes = json.load(f)

    with open("data/scholarships.json") as f:
        scholarships = json.load(f)

    with open("data/jobs_internships.json") as f:
        jobs_data = json.load(f)

    user_documents = user.get("documents_available", [])

    eligible_schemes = []
    eligible_scholarships = []
    eligible_jobs = []

    # ================== GOVERNMENT SCHEMES ==================
    for scheme in schemes:
        eligible, reasons = check_scheme_eligibility(user, scheme)
        if not eligible:
            continue

        status = deadline_status(scheme["application"]["end_date"])
        if status["expired"]:
            continue

        doc_status = document_readiness(
            scheme["documents_required"],
            user_documents
        )

        priority = calculate_priority(
            scheme["benefits"],
            status,
            len(reasons)
        )

        eligible_schemes.append({
            "id": scheme["id"],
            "name": scheme["name"],
            "description": scheme["description"],
            "benefits": scheme["benefits"],
            "deadline": status,
            "documents": doc_status,
            "priority_score": priority,
            "official_link": scheme["application"]["official_link"]
        })

    # ================== SCHOLARSHIPS ==================
    # Run ONLY if scholarship-related fields exist
    if all(key in user for key in ["education", "marks", "income", "category", "state"]):
        for scholarship in scholarships:
            eligible, reasons = check_scholarship_eligibility(user, scholarship)
            if not eligible:
                continue

            status = deadline_status(scholarship["application"]["end_date"])
            if status["expired"]:
                continue

            doc_status = document_readiness(
                scholarship["documents_required"],
                user_documents
            )

            priority = calculate_priority(
                scholarship["benefits"],
                status,
                len(reasons)
            )

            eligible_scholarships.append({
                "id": scholarship["id"],
                "name": scholarship["name"],
                "description": scholarship["description"],
                "benefits": scholarship["benefits"],
                "deadline": status,
                "documents": doc_status,
                "priority_score": priority,
                "official_link": scholarship["application"]["official_link"]
            })

    # ================== JOBS & INTERNSHIPS ==================
    for job in jobs_data:
        if job["type"] != user.get("opportunity_type"):
            continue

        eligible, reasons, skill_ratio = check_job_eligibility(user, job)
        if not eligible:
            continue

        status = deadline_status(job["application"]["end_date"])
        if status["expired"]:
            continue

        score, level = job_suitability_score(
            skill_ratio,
            user.get("experience_years", 0)
        )

        matched_skills = list(
            set(user.get("skills", []))
            .intersection(job["eligibility"]["skills_required"])
        )

        eligible_jobs.append({
            "id": job["id"],
            "type": job["type"],
            "title": job["title"],
            "company": job["company"],
            "location": job["location"],
            "work_mode": job["work_mode"],
            "package": job["package"],
            "deadline": status,
            "matched_skills": matched_skills,
            "suitability_score": score,
            "suitability_level": level,
            "apply_link": job["application"]["link"]
        })

    # ---------- SORTING ----------
    eligible_schemes.sort(key=lambda x: x["priority_score"], reverse=True)
    eligible_scholarships.sort(key=lambda x: x["priority_score"], reverse=True)
    eligible_jobs.sort(key=lambda x: x["suitability_score"], reverse=True)

    # ---------- RESPONSE ----------
    return jsonify({
        "profile_used": user,
        "results": {
            "government_schemes": eligible_schemes,
            "scholarships": eligible_scholarships,
            "jobs_and_internships": eligible_jobs
        }
    })


if __name__ == "__main__":
    app.run(debug=True)
