from app.services.ondemand import call_agent
from app.services.mock_agents import mock_agent_response
import os

# Use mock mode if OnDemand API is not available
USE_MOCK_MODE = os.getenv("USE_MOCK_MODE", "true").lower() == "true"

AGENTS = {
    "review_intake": "696246a7ac9b040cc2f750e3",
    "purchase_verification": "6962475bb2795e4f7116f435",
    "experience_consistency": "69624ac8c7d6dfdf7e3379aa",
    "text_authenticity": "6962480bc7d6dfdf7e3379a9",
    "media_authenticity": "6962490eac9b040cc2f750e4",
    "trust_score": "69624affc7d6dfdf7e3379ab",
}


def safe_call_agent(agent_key, message):
    """Call agent with fallback to mock mode"""
    if USE_MOCK_MODE:
        print(f"🔄 Using MOCK mode for {agent_key}")
        return mock_agent_response(agent_key, message)
    
    try:
        return call_agent(AGENTS[agent_key], message)
    except Exception as e:
        print(f"⚠️ OnDemand API failed for {agent_key}, using mock: {e}")
        return mock_agent_response(agent_key, message)


def normalize_keys(data: dict):
    mapping = {
        "needspurchaseverification": "needs_purchase_verification",
        "needsexperienceconsistencycheck": "needs_experience_consistency_check",
        "needstextauthenticitycheck": "needs_text_authenticity_check",
        "needsmediaauthenticitycheck": "needs_media_authenticity_check",
        "consistencyscore": "consistency_score",
        "inconsistency_flags": "issues_found",
    }

    normalized = {}
    for key, value in data.items():
        clean = key.replace("_", "").lower()
        if clean in mapping:
            normalized[mapping[clean]] = value
        else:
            normalized[key] = value
    return normalized


def run_review_flow(input_data: dict):
    """
    input_data example:
    {
      "business_id": "...",
      "bill_id": "...",
      "review_text": "...",
      "has_media": false
    }
    """

    # 1️⃣ Review Intake
    intake_raw = safe_call_agent("review_intake", input_data)
    intake = normalize_keys(intake_raw)

    # Defaults
    purchase_verified = False
    consistency_score = 0.5
    ai_generated_probability = 0.5
    media_authentic = True

    # 2️⃣ Purchase Verification
    if intake.get("needs_purchase_verification"):
        purchase_raw = safe_call_agent("purchase_verification", {"bill_id": input_data.get("bill_id", "")})
        purchase_verified = purchase_raw.get("purchase_verified", False)

    # 3️⃣ Experience Consistency
    if intake.get("needs_experience_consistency_check"):
        consistency_raw = safe_call_agent("experience_consistency", input_data.get("review_text", ""))
        consistency = normalize_keys(consistency_raw)
        consistency_score = consistency.get("consistency_score", 0.5)

    # 4️⃣ Text Authenticity
    if intake.get("needs_text_authenticity_check"):
        text_raw = safe_call_agent("text_authenticity", input_data.get("review_text", ""))
        ai_generated_probability = text_raw.get("ai_generated_probability", 0.5)

    # 5️⃣ Media Authenticity
    if intake.get("needs_media_authenticity_check") and input_data.get("has_media"):
        media_raw = safe_call_agent("media_authenticity", "User uploaded media")
        media_authentic = media_raw.get("media_authentic", True)

    # 6️⃣ Trust Score Agent (CLEAN INPUT)
    trust_input = {
        "purchase_verified": purchase_verified,
        "consistency_score": consistency_score,
        "ai_generated_probability": ai_generated_probability,
        "media_authentic": media_authentic,
    }

    trust_result = safe_call_agent("trust_score", trust_input)

    return trust_result

