# 🎨 Verified Review System - Frontend

## 📁 What's This?

A beautiful, interactive frontend for your AI-powered review verification system. Built with pure HTML, CSS, and JavaScript - no build tools needed!

---

## 🚀 How to Run

### Step 1: Make Sure Backend is Running

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

Backend should be running on: http://127.0.0.1:8000

### Step 2: Open the Frontend

**Option A: Double-click** `index.html` (Simple!)

**Option B: Use a local server** (Better - avoids CORS issues)

```bash
cd frontend
python3 -m http.server 8080
```

Then open: http://localhost:8080

**Option C: Use VS Code Live Server**
- Install "Live Server" extension
- Right-click `index.html` → "Open with Live Server"

---

## 🧪 How to Test

### Test Case 1: Trusted Review ✅

```
Business ID: starbucks_downtown_01
Bill ID: BILL_SBX20260115_789
Review: Great coffee! The barista was friendly and the place was clean. Coffee was made perfectly and prices are reasonable.
Has Media: ☐ No
```

**Expected:** High Trust Score (80+)

### Test Case 2: Suspicious Review ⚠️

```
Business ID: tech_store_01
Bill ID: 12345
Review: This is the best phone ever! Amazing perfect wonderful! Best purchase of my life!
Has Media: ☐ No
```

**Expected:** Low Trust Score (30-50)

### Test Case 3: Medium Trust Review 📊

```
Business ID: restaurant_001
Bill ID: ORD_REST_456ABC
Review: Food was okay. Service could be better.
Has Media: ☐ No
```

**Expected:** Medium Trust Score (50-70)

---

## 🎨 Features

### ✨ What You See:

1. **Stats Dashboard**
   - 6 AI Agents
   - 3 Custom Tools
   - 100% Verification

2. **Review Submission Form**
   - Business ID input
   - Order/Bill ID input
   - Review text area
   - Media checkbox

3. **Loading Animation**
   - Shows all 6 agents working
   - Progress indicators
   - Professional loading spinner

4. **Results Display**
   - Large trust score (0-100)
   - Trust level badge (Low/Medium/High)
   - Detailed breakdown:
     - Purchase Points (0-25)
     - Consistency Points (0-20)
     - Text Authenticity Points (0-20)
     - Media Points (0-10)
   - Recommendation message
   - Action status

5. **Color-Coded Results**
   - 🟢 Green: High Trust (80-100)
   - 🟠 Orange: Medium Trust (50-79)
   - 🔴 Red: Low Trust (0-49)

---

## 🔧 How It Works

```
User Input (Form)
    ↓
JavaScript converts to JSON
    ↓
POST to: http://127.0.0.1:8000/api/review
    ↓
Backend calls 6 OnDemand agents
    ↓
Trust score calculated
    ↓
Results displayed beautifully
```

---

## 🎥 Perfect for Demo Video!

### What to Show:

1. **Start:** Open the frontend, show clean UI
2. **Form:** Fill in a realistic review
3. **Loading:** Show all 6 agents activating (looks cool!)
4. **Results:** Display trust score with breakdown
5. **Compare:** Show good vs bad review side-by-side

### Demo Script:

> "This is our Verified Review System. Users submit their review along with their order ID. Our system uses 6 specialized AI agents to verify authenticity. Watch as each agent analyzes different aspects... And here's the final trust score with a complete breakdown!"

---

## 📱 Responsive Design

Works on:
- ✅ Desktop (optimal)
- ✅ Tablet (good)
- ✅ Mobile (responsive)

---

## 🎨 Customization

### Change Colors:
Edit these in the `<style>` section:

```css
/* Primary gradient */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* Change to your brand colors */
background: linear-gradient(135deg, #YOUR_COLOR_1 0%, #YOUR_COLOR_2 100%);
```

### Change API URL:
If you deploy backend, update this in the `<script>` section:

```javascript
const API_BASE_URL = 'http://127.0.0.1:8000';
// Change to:
const API_BASE_URL = 'https://your-backend-url.com';
```

---

## 🐛 Troubleshooting

### Error: "Failed to fetch"
- ✅ Make sure backend is running
- ✅ Check backend URL is correct
- ✅ Try using a local server instead of file://

### CORS Error
- ✅ Backend needs CORS enabled (already done in your FastAPI)
- ✅ Use a local server, not direct file opening

### Agents not showing results
- ✅ Check browser console for errors (F12)
- ✅ Verify API response format matches expected structure

---

## 📊 Project Structure

```
frontend/
├── index.html          ← Main file (single-page app)
└── README.md           ← This file

backend/
├── app/
│   ├── main.py
│   ├── routes/
│   └── ...
└── requirements.txt
```

---

## 🚀 Next Steps

1. ✅ Test with different inputs
2. ✅ Take screenshots for documentation
3. ✅ Record demo video
4. ⏳ Deploy backend (Railway, Render, Vercel)
5. ⏳ Update API_BASE_URL with deployed URL
6. ⏳ Optional: Add more features (file upload, history, etc.)

---

## 💡 Tips for Hackathon Presentation

### What Judges Love:
- ✅ Clean, professional UI
- ✅ Shows technical complexity (6 agents!)
- ✅ Real-world applicability
- ✅ Live demo that works
- ✅ Clear value proposition

### Demo Tips:
- Practice the flow 2-3 times
- Have backup screenshots if WiFi fails
- Explain why each agent matters
- Show both approved and rejected reviews
- Mention real-world impact (fake reviews cost billions)

---

## 🏆 You're Ready!

Your project now has:
- ✅ 6 AI Agents
- ✅ 3 Custom Tools
- ✅ Chat API Integration
- ✅ Media API Integration
- ✅ Working Backend
- ✅ Beautiful Frontend
- ✅ Demo-ready

**Good luck with your hackathon! 🚀**
