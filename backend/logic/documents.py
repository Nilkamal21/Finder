DOCUMENT_GUIDE = {
    "Aadhaar Card": [
        "Visit nearest Aadhaar Enrolment Centre",
        "Carry proof of identity and address",
        "Complete biometric verification",
        "Receive Aadhaar by post or download online"
    ],

    "Income Certificate": [
        "Visit state government income certificate portal",
        "Login using Aadhaar or mobile number",
        "Fill income details and upload documents",
        "Submit and wait for approval"
    ],

    "Caste Certificate": [
        "Apply on state caste certificate portal",
        "Upload caste proof and address proof",
        "Verification by local authority",
        "Download certificate after approval"
    ],

    "Bank Passbook": [
        "Visit your bank branch",
        "Open a savings account if not available",
        "Collect updated passbook from bank"
    ],

    "Marksheet": [
        "Collect from school/college office",
        "Or download from official education board portal"
    ],

    "College ID Card": [
        "Contact college administration office",
        "Submit ID card request form",
        "Collect ID card once issued"
    ],

    "Admission Proof": [
        "Download admission receipt from college portal",
        "Or request admission letter from college office"
    ],

    "Ration Card": [
        "Apply on state food & supply portal",
        "Upload family details and address proof",
        "Verification by local authority",
        "Download ration card after approval"
    ]
}


def document_readiness(required_docs, available_docs):
    available = []
    missing = []

    for doc in required_docs:
        if doc in available_docs:
            available.append(doc)
        else:
            missing.append({
                "document": doc,
                "how_to_get": DOCUMENT_GUIDE.get(
                    doc,
                    ["Visit nearest government office for guidance"]
                )
            })

    return {
        "available_documents": available,
        "missing_documents": missing,
        "ready": len(missing) == 0
    }
