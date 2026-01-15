"""
Mock/Demo mode for testing without OnDemand API
This simulates agent responses for frontend testing
"""

def mock_agent_response(agent_type, message):
    """Return mock responses for each agent type"""
    
    if agent_type == "review_intake":
        return {
            "needs_purchase_verification": True,
            "needs_experience_consistency_check": True,
            "needs_text_authenticity_check": True,
            "needs_media_authenticity_check": False,
            "summary": "Customer review with purchase proof"
        }
    
    elif agent_type == "purchase_verification":
        # Check if bill ID looks valid
        bill_id = message.get("bill_id", "")
        is_valid = len(bill_id) >= 8 and any(c.isalpha() for c in bill_id) and any(c.isdigit() for c in bill_id)
        
        return {
            "purchase_verified": is_valid,
            "confidence": 0.85 if is_valid else 0.15,
            "notes": "Valid bill format" if is_valid else "Suspicious bill format"
        }
    
    elif agent_type == "experience_consistency":
        text = message if isinstance(message, str) else message.get("review_text", "")
        
        # Simple checks
        exaggerated_words = ["best ever", "worst ever", "perfect", "terrible", "amazing", "horrible"]
        exaggeration_count = sum(1 for word in exaggerated_words if word in text.lower())
        word_count = len(text.split())
        
        if word_count < 10:
            score = 0.3
        elif exaggeration_count > 2:
            score = 0.4
        elif word_count > 50:
            score = 0.9
        else:
            score = 0.75
        
        return {
            "consistency_score": score,
            "issues_found": ["Too many exaggerations"] if exaggeration_count > 2 else []
        }
    
    elif agent_type == "text_authenticity":
        text = message if isinstance(message, str) else message.get("review_text", "")
        
        # Check for AI-like patterns
        ai_words = ["delve", "furthermore", "moreover", "comprehensive", "multifaceted"]
        ai_count = sum(1 for word in ai_words if word in text.lower())
        
        ai_prob = min(ai_count * 0.25, 0.9)
        
        return {
            "ai_generated_probability": ai_prob,
            "verdict": "ai" if ai_prob > 0.6 else "human"
        }
    
    elif agent_type == "media_authenticity":
        return {
            "media_authentic": True,
            "authenticity_score": 0.85,
            "flags": []
        }
    
    elif agent_type == "trust_score":
        # Calculate trust score from input
        purchase_verified = message.get("purchase_verified", False)
        consistency_score = message.get("consistency_score", 0.5)
        ai_generated_probability = message.get("ai_generated_probability", 0.5)
        media_authentic = message.get("media_authentic", True)
        
        # Scoring
        base = 50
        purchase_pts = 25 if purchase_verified else 0
        consistency_pts = int(consistency_score * 20)
        text_pts = int((1 - ai_generated_probability) * 15)
        media_pts = 10 if media_authentic else 0
        
        final_score = base + purchase_pts + consistency_pts + text_pts + media_pts
        final_score = min(max(final_score, 0), 100)
        
        # Determine level
        if final_score >= 80:
            level = "High"
            rec = "Review appears trustworthy and verified"
            action = "approve"
        elif final_score >= 50:
            level = "Medium"
            rec = "Review has some verification concerns"
            action = "review"
        else:
            level = "Low"
            rec = "Review requires manual review or rejection"
            action = "reject"
        
        return {
            "final_trust_score": final_score,
            "trust_level": level,
            "breakdown": {
                "purchase_points": purchase_pts,
                "consistency_points": consistency_pts,
                "text_authenticity_points": text_pts,
                "media_points": media_pts
            },
            "recommendation": rec,
            "action": action
        }
    
    # Default fallback
    return {}
