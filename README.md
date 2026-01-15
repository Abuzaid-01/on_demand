# OnDemand Verified Review System 🔍

A multi-agent AI system for verifying the authenticity of business reviews, built for the OnDemand DTU Hackathon Sponsor Track.

## 🎯 Project Overview

This system uses **6 specialized AI agents** and **3 custom tools** to analyze and verify customer reviews through multiple validation layers:

1. **Review Intake Agent** - Extracts and structures review data
2. **Purchase Verification Agent** - Validates bill/purchase authenticity
3. **Experience Consistency Agent** - Checks review against business history
4. **Text Authenticity Agent** - Detects fake/AI-generated content
5. **Media Authenticity Agent** - Verifies images/videos (if provided)
6. **Trust Score Agent** - Generates final trust score (0-100)

## ✅ Hackathon Requirements

- ✅ **6 AI Agents** (mandatory) - All implemented
- ✅ **3 Custom Tools** (mandatory) - Review Processing, Authenticity Validation, Trust Scoring
- ✅ **Chat API Integration** (mandatory) - OnDemand Chat API
- ✅ **Media API Integration** (mandatory) - OnDemand Media API support
- ✅ **Functional Demo** - Complete frontend + backend

## 🏗️ Architecture

```
Frontend (HTML/CSS/JS)
    ↓
FastAPI Backend
    ↓
Agent Orchestrator
    ↓
6 AI Agents (OnDemand Platform)
    ↓
3 Custom Tools (11 API Endpoints)
```

## 📂 Project Structure

```
brainwave/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI app entry point
│   │   ├── core/                   # Core configurations
│   │   ├── services/
│   │   │   ├── ondemand.py         # OnDemand API integration
│   │   │   └── mock_agents.py      # Mock responses for testing
│   │   ├── orchestrator/
│   │   │   └── review_flow.py      # Multi-agent orchestration
│   │   └── routes/
│   │       ├── review.py           # Main review endpoint
│   │       └── tools.py            # 3 custom tools (11 endpoints)
│   ├── .env.example                # Environment variables template
│   └── venv/                       # Python virtual environment
└── frontend/
    └── index.html                  # Single-page application
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.11+
- OnDemand API Key
- Git

### 1. Clone Repository
```bash
git clone https://github.com/Abuzaid-01/on_demand.git
cd on_demand
```

### 2. Backend Setup
```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn requests python-dotenv python-multipart

# Configure environment
cp .env.example .env
# Edit .env and add your ONDEMAND_API_KEY
```

### 3. Start Backend Server
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

Server will run at: `http://127.0.0.1:8000`

### 4. Open Frontend
Simply open `frontend/index.html` in your browser, or:
```bash
cd frontend
python3 -m http.server 8080
```

Then visit: `http://localhost:8080`

## 🔑 Agent IDs

All agents are deployed on the OnDemand platform:

- **Review Intake**: `696246a7ac9b040cc2f750e3`
- **Purchase Verification**: `6962475bb2795e4f7116f435`
- **Experience Consistency**: `69624ac8c7d6dfdf7e3379aa`
- **Text Authenticity**: `6962480bc7d6dfdf7e3379a9`
- **Media Authenticity**: `6962490eac9b040cc2f750e4`
- **Trust Score**: `69624affc7d6dfdf7e3379ab`

## 🛠️ API Endpoints

### Main Endpoint
- `POST /api/review` - Submit review for verification

### Tool 1: Review Processing (3 endpoints)
- `POST /tools/review/intake`
- `POST /tools/review/consistency-check`
- `POST /tools/verify/purchase`

### Tool 2: Authenticity Validation (5 endpoints)
- `POST /tools/auth/text`
- `POST /tools/auth/media`
- `POST /tools/media/upload`
- `GET /tools/auth/checks/{review_id}`
- `GET /tools/auth/status/{review_id}`

### Tool 3: Trust Scoring (3 endpoints)
- `POST /tools/trust/score`
- `GET /tools/trust/history/{business_id}`
- `GET /tools/trust/aggregate/{business_id}`

## 🧪 Testing

### Test with Real OnDemand Agents
```bash
# Set in .env
USE_MOCK_MODE=false
```

### Test with Mock Data (for development)
```bash
# Set in .env
USE_MOCK_MODE=true
```

### Example Request
```bash
curl -X POST http://127.0.0.1:8000/api/review \
  -H "Content-Type: application/json" \
  -d '{
    "business_id": "tech_store_01",
    "bill_id": "BILL_TECH_2026_ABC789",
    "review_text": "Bought a new laptop here. Great build quality and the staff was very helpful!",
    "has_media": false
  }'
```

### Example Response
```json
{
  "trust_score": 85,
  "status": "verified",
  "verification_details": {
    "purchase_verified": true,
    "experience_consistent": true,
    "text_authentic": true,
    "media_authentic": true
  }
}
```

## 📊 Trust Score Calculation

The final trust score is calculated by the Trust Score Agent using weighted factors:

- Purchase Verification (30%)
- Experience Consistency (25%)
- Text Authenticity (25%)
- Media Authenticity (20%)

**Score Ranges:**
- 80-100: ✅ Highly Trusted (Green)
- 50-79: ⚠️ Moderate Trust (Orange)
- 0-49: ❌ Low Trust (Red)

## 🎨 Frontend Features

- Real-time review submission
- Loading animation showing all 6 agents processing
- Trust score visualization with color coding
- Detailed verification breakdown
- Responsive design

## 🔒 Security

- API keys stored in `.env` (not committed to git)
- CORS enabled for local development
- Input validation on all endpoints
- Error handling with fallback to mock mode

## 🐛 Troubleshooting

### 404 Error from OnDemand API
- Ensure `ONDEMAND_BASE_URL` ends with `/v1`
- Verify agent IDs are correct

### CORS Error
- Check `CORSMiddleware` is enabled in `main.py`
- Ensure frontend origin is allowed

### Port Already in Use
```bash
lsof -ti:8000 | xargs kill -9
```

## 📝 Environment Variables

Create `backend/.env` with:
```
ONDEMAND_API_KEY=your_api_key_here
ONDEMAND_BASE_URL=https://api.on-demand.io/v1
USE_MOCK_MODE=false
```

## 🏆 Hackathon Submission

**Team/Developer**: Abuzaid  
**Track**: OnDemand Sponsor Track  
**Repository**: https://github.com/Abuzaid-01/on_demand.git  
**Demo**: [Add demo video link here]

## 📄 License

MIT License - Feel free to use for learning and projects!

## 🤝 Contributing

This is a hackathon project, but contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📧 Contact

For questions or issues, open an issue on GitHub or contact via the repository.

---

Built with ❤️ for OnDemand DTU Hackathon
