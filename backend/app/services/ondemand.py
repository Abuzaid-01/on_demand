import os
import requests
from dotenv import load_dotenv

load_dotenv()

ONDEMAND_API_KEY = os.getenv("ONDEMAND_API_KEY")

ONDEMAND_BASE_URL = "https://api.on-demand.io"

HEADERS = {
    "Authorization": f"Bearer {ONDEMAND_API_KEY}",
    "Content-Type": "application/json"
}


# def call_agent(agent_id: str, message):
#     payload = {
#         "agent_id": agent_id,
#         "message": message
#     }

#     response = requests.post(
#         f"{ONDEMAND_BASE_URL}/chat",
#         headers=HEADERS,
#         json=payload,
#         timeout=60
#     )

#     # Better error handling
#     if response.status_code != 200:
#         print(f"❌ OnDemand API Error: {response.status_code}")
#         print(f"Response: {response.text}")
#         response.raise_for_status()
    
#     return response.json()


import json

def call_agent(agent_id: str, message):
    """
    Call OnDemand agent via API
    
    For OnDemand platform, the typical endpoint structure is:
    POST https://api.on-demand.io/v1/agents/{agent_id}/run
    or
    POST https://api.on-demand.io/chat
    """
    
    # Convert message to string if it's a dict
    if isinstance(message, dict):
        message_text = json.dumps(message)
    else:
        message_text = str(message)
    
    payload = {
        "agentId": agent_id,
        "sessionId": "demo-session",
        "endUserId": "demo-user",
        "message": message_text
    }

    print(f"🔍 Calling OnDemand agent: {agent_id}")
    print(f"📤 Endpoint: {ONDEMAND_BASE_URL}/chat")
    
    try:
        response = requests.post(
            f"{ONDEMAND_BASE_URL}/chat",
            headers=HEADERS,
            json=payload,
            timeout=30
        )

        print(f"📥 Response status: {response.status_code}")
        
        if response.status_code != 200:
            print(f"❌ OnDemand API Error: {response.status_code}")
            print(f"Response: {response.text}")
            response.raise_for_status()
        
        data = response.json()
        print(f"✅ Response received: {type(data)}")

        # 🔥 SAFE EXTRACTION - OnDemand returns nested structure
        if isinstance(data, dict):
            # Try to extract content from various possible structures
            if "message" in data and isinstance(data["message"], dict):
                if "content" in data["message"]:
                    content = data["message"]["content"]
                    if isinstance(content, str):
                        try:
                            parsed = json.loads(content)
                            print(f"✅ Parsed JSON from content: {parsed}")
                            return parsed
                        except json.JSONDecodeError:
                            print(f"⚠️ Content is not JSON: {content}")
                            return {"raw_text": content}
            
            # Maybe it's directly in data
            if "content" in data:
                content = data["content"]
                if isinstance(content, str):
                    try:
                        return json.loads(content)
                    except json.JSONDecodeError:
                        return {"raw_text": content}
            
            # Return as-is if it's already a dict with expected fields
            return data

        return {}
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
        raise
