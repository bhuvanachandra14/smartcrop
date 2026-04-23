from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import random
import time
import os
from dotenv import load_dotenv
import google.generativeai as genai
from groq import Groq
import re

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

groq_client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None

import urllib.request
import json
import ssl
from urllib.parse import quote

app = FastAPI(title="Smart Crop Advisory API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all origins for local development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatMessage(BaseModel):
    message: str
    language: str = "en"
    latitude: Optional[float] = None
    longitude: Optional[float] = None

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Smart Crop Advisory API is running."}

@app.post("/api/chat")
async def chat_endpoint(data: ChatMessage):
    if not (GEMINI_API_KEY or GROQ_API_KEY):
        return {
            "reply": "⚠️ AI API Keys are missing! Please add either GEMINI_API_KEY or GROQ_API_KEY to your backend/.env file to enable the advisory assistant.",
            "language": data.language
        }
    
    # Exact model names from your list_models diagnostic
    MODELS_TO_TRY = [
        'models/gemini-2.0-flash',
        'models/gemini-2.0-flash-lite',
        'models/gemini-flash-latest',
        'models/gemini-pro-latest',
        'models/gemini-2.5-flash',
        'models/gemini-2.0-flash-lite-001'
    ]
    
    try:
        prompt = f"You are a highly knowledgeable, simple-spoken agricultural advisor for small-scale farmers in India. A farmer asks you: '{data.message}'. Answer clearly, concisely, and supportively. Do not use markdown that the voice TTS cannot read properly. Keep your answer under 3 sentences."
        
        reply_text = None
        last_error = ""
        
        print(f"\n--- AI Request: '{data.message[:30]}...' ---")

        # --- TIER 1: GROQ (FASTEST) ---
        if groq_client:
            try:
                print("-> Groq (Llama 3.3):", end=" ", flush=True)
                chat_completion = groq_client.chat.completions.create(
                    messages=[{"role": "user", "content": prompt}],
                    model="llama-3.3-70b-versatile",
                    max_tokens=256
                )
                reply_text = chat_completion.choices[0].message.content
                if reply_text:
                    print("✅")
            except Exception as e:
                print(f"⌛ Groq unavailable ({str(e)[:20]}...)")

        # --- TIER 2: GEMINI CYCLER (FALLBACK) ---
        if not reply_text:
            for model_name in MODELS_TO_TRY:
                try:
                    print(f"-> {model_name}:", end=" ", flush=True)
                    model = genai.GenerativeModel(model_name)
                    response = model.generate_content(prompt)
                    reply_text = response.text
                    if reply_text:
                        print("✅")
                        break 
                except Exception as e:
                    last_error = str(e)
                    if "429" in last_error:
                        print("⌛ Quota")
                        continue 
                    elif "404" in last_error:
                        print("❓ 404")
                        continue
                    else:
                        print(f"❌ {last_error[:30]}")
                        continue 
        
        if not reply_text:
            if "429" in last_error:
                reply_text = "🌿 I am busy helping many farmers right now! Please try asking me again in 5 minutes. (Reason: Daily free limit reached for all models)"
            else:
                reply_text = "🌿 I'm having a bit of trouble connecting to my database. Please ask again in a moment!"
                
    except Exception as e:
        print(f"Critical error: {e}")
        reply_text = "🌿 I'm currently performing some farm maintenance. Please try again shortly."
        
    return {
        "reply": reply_text,
        "language": data.language
    }

@app.get("/api/weather")
async def get_weather(lat: float, lon: float):
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&hourly=relative_humidity_2m,precipitation,windspeed_10m"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        with urllib.request.urlopen(req, context=ctx) as response:
            data = json.loads(response.read().decode())
            current = data.get("current_weather", {})
            wmo_code = current.get("weathercode", 0)
            if wmo_code <= 3:
                condition = "Sunny" if wmo_code == 0 else "Cloudy"
            elif 51 <= wmo_code <= 67 or 80 <= wmo_code <= 82:
                condition = "Rain"
            elif 95 <= wmo_code <= 99:
                condition = "Thunderstorm"
            else:
                condition = "Clear"
            
            humidity = 60
            precipitation = 0.0
            wind_speed = current.get("windspeed", 0.0)
            if "hourly" in data:
                if "relative_humidity_2m" in data["hourly"]:
                    humidity = data["hourly"]["relative_humidity_2m"][0]
                if "precipitation" in data["hourly"]:
                    precipitation = data["hourly"]["precipitation"][0]
            
            suggestions = ["Ideal time for irrigation."]
            if precipitation > 2.0:
                suggestions = ["Heavy rain expected. High humidity. Pause pesticide spraying.", "Ensure proper field drainage."]
            elif wind_speed > 25.0:
                suggestions = ["High winds. Do not spray chemicals today."]
                
            return {
                "temperature": current.get("temperature", 25.0),
                "condition": condition,
                "humidity": humidity,
                "precipitation": precipitation,
                "wind_speed": wind_speed,
                "suggestions": suggestions,
                "alert": random.choice([None, "High heat index warning.", None]) if current.get("temperature", 0) > 35 else None
            }
    except Exception as e:
        print(f"Weather API Error: {e}")
        return {
            "temperature": round(random.uniform(20.0, 35.0), 1),
            "condition": random.choice(["Sunny", "Cloudy", "Rain", "Thunderstorm"]),
            "humidity": round(random.uniform(40.0, 90.0), 1),
            "precipitation": 0.0,
            "wind_speed": 10.0,
            "suggestions": ["Using fallback offline weather data."],
            "alert": "Using fallback offline weather data."
        }

@app.get("/api/prices")
async def get_prices(q: Optional[str] = None):
    try:
        api_key = "579b464db66ec23bdd00000130bbb25dcadc405977114124fb28a01f"
        resource_id = "9ef84268-d588-465a-a308-a864a43d0070"
        url = f"https://api.data.gov.in/resource/{resource_id}?api-key={api_key}&format=json&limit=5"
        
        if q:
            from urllib.parse import quote
            encoded_q = quote(q.capitalize())
            url += f"&filters[commodity]={encoded_q}"
            
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        
        with urllib.request.urlopen(req, context=ctx) as response:
            data = json.loads(response.read().decode())
            records = data.get("records", [])
            return {"status": "ok", "prices": records}
            
    except Exception as e:
        print(f"Prices API Error: {e}")
        return {"status": "error", "prices": [
            {"commodity": "Wheat", "modal_price": 2125, "market": f"Mock Market (Error: {str(e)})"},
            {"commodity": "Rice", "modal_price": 3000, "market": "Mock Market"},
            {"commodity": "Maize", "modal_price": 1962, "market": "Mock Market"}
        ]}

@app.post("/api/disease-detection")
async def detect_disease(file: UploadFile = File(...)):
    from PIL import Image
    import io
    import colorsys

    # Read the actual uploaded image
    contents = await file.read()
    img = Image.open(io.BytesIO(contents)).convert("RGB")
    img = img.resize((128, 128))  # Normalize size for analysis

    pixels = list(img.getdata())
    total = len(pixels)

    # Accumulate HSV channel stats across all pixels
    h_vals, s_vals, v_vals = [], [], []
    brown_count = yellow_count = white_count = dark_count = green_count = 0

    for r, g, b in pixels:
        h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
        h_vals.append(h)
        s_vals.append(s)
        v_vals.append(v)

        # Green: hue 0.22–0.45, decent saturation, good brightness
        if 0.22 <= h <= 0.45 and s > 0.25 and v > 0.25:
            green_count += 1
        # Yellow/chartreuse: hue 0.10–0.22, saturation > 0.3
        elif 0.10 <= h < 0.22 and s > 0.30:
            yellow_count += 1
        # Brown/rust: low hue (0.0–0.10 or 0.95–1.0), medium saturation, medium brightness
        elif (h <= 0.10 or h >= 0.95) and s > 0.20 and 0.15 < v < 0.75:
            brown_count += 1
        # White/grey-white: low saturation, high brightness (powdery mildew)
        elif s < 0.15 and v > 0.75:
            white_count += 1
        # Very dark: low brightness (necrosis, late blight)
        elif v < 0.18:
            dark_count += 1

    green_pct  = green_count  / total
    yellow_pct = yellow_count / total
    brown_pct  = brown_count  / total
    white_pct  = white_count  / total
    dark_pct   = dark_count   / total

    avg_s = sum(s_vals) / total
    avg_v = sum(v_vals) / total

    # ── Decision logic based on agricultural color science ──────────────────
    if green_pct > 0.60:
        disease     = "Healthy"
        confidence  = round(0.72 + green_pct * 0.25, 2)
        recommendation = (
            "Your crop looks healthy! 🌿 Continue regular irrigation and monitor for "
            "early signs of stress. Apply balanced NPK fertilizer for sustained growth."
        )

    elif white_pct > 0.18 and avg_s < 0.25:
        disease     = "Powdery Mildew"
        confidence  = round(0.70 + white_pct * 1.2, 2)
        recommendation = (
            "White powdery coating detected on the leaf surface — classic sign of Powdery Mildew. "
            "Increase air circulation between plants. Spray Sulphur 80% WP (3 g/litre) or "
            "Karathane every 7 days. Avoid excess nitrogen fertilizer."
        )

    elif dark_pct > 0.20 and brown_pct > 0.10:
        disease     = "Late Blight"
        confidence  = round(0.68 + dark_pct * 0.9, 2)
        recommendation = (
            "Dark necrotic lesions detected — possible Late Blight (Phytophthora infestans). "
            "This is highly destructive. Spray Metalaxyl + Mancozeb (Ridomil Gold) immediately. "
            "Remove and destroy severely infected plants. Avoid overhead irrigation."
        )

    elif brown_pct > 0.15 and yellow_pct > 0.08:
        disease     = "Early Blight"
        confidence  = round(0.70 + brown_pct * 0.80, 2)
        recommendation = (
            "Brown spots with yellow halos detected — signs of Early Blight (Alternaria solani). "
            "Remove affected lower leaves. Spray Mancozeb 75% WP (2.5 g/litre) every 10 days. "
            "Ensure proper field drainage and avoid splashing water on leaves."
        )

    elif yellow_pct > 0.20:
        disease     = "Nutrient Deficiency (Chlorosis)"
        confidence  = round(0.65 + yellow_pct * 0.70, 2)
        recommendation = (
            "Widespread yellowing (Chlorosis) detected. Likely causes: Nitrogen deficiency "
            "(apply Urea 46% @ 5 g/litre foliar spray), Iron deficiency (apply FeSO4 0.5%), "
            "or waterlogging. Check soil drainage and do a soil pH test."
        )

    elif brown_pct > 0.12:
        disease     = "Leaf Spot (Fungal)"
        confidence  = round(0.66 + brown_pct * 0.75, 2)
        recommendation = (
            "Brown irregular spots detected — likely Leaf Spot disease. "
            "Avoid overhead watering. Apply Copper Oxychloride (3 g/litre) or "
            "Hexaconazole spray every 14 days. Improve plant spacing for airflow."
        )

    else:
        disease     = "Stress / Early Symptoms"
        confidence  = round(0.55 + avg_s * 0.3, 2)
        recommendation = (
            "Mild discoloration detected — possible early stress or mixed symptoms. "
            "Monitor closely over the next 3–5 days. Check soil moisture, "
            "ensure adequate sunlight, and watch for any new spots or lesions."
        )

    confidence = min(round(confidence, 2), 0.97)

    return {
        "disease":        disease,
        "confidence":     confidence,
        "recommendation": recommendation,
        "filename":       file.filename,
        "analysis": {
            "green_pct":  round(green_pct * 100, 1),
            "yellow_pct": round(yellow_pct * 100, 1),
            "brown_pct":  round(brown_pct * 100, 1),
            "white_pct":  round(white_pct * 100, 1),
            "dark_pct":   round(dark_pct * 100, 1),
        }
    }

# ── Soil type map by Indian state ──────────────────────────────────────────
STATE_SOIL_MAP = {
    # Black (Regur) soils – Deccan Plateau
    "Maharashtra": "Black",
    "Gujarat": "Black",
    "Madhya Pradesh": "Black",
    "Chhattisgarh": "Black",
    "Telangana": "Black",
    "Andhra Pradesh": "Black",
    "Karnataka": "Black",
    # Alluvial / Loamy – Indo-Gangetic Plain
    "Uttar Pradesh": "Alluvial",
    "Bihar": "Alluvial",
    "Punjab": "Alluvial",
    "Haryana": "Alluvial",
    "West Bengal": "Alluvial",
    "Assam": "Alluvial",
    "Delhi": "Alluvial",
    # Red & laterite
    "Tamil Nadu": "Red",
    "Odisha": "Red",
    "Jharkhand": "Red",
    "Goa": "Laterite",
    "Kerala": "Laterite",
    # Sandy / Arid
    "Rajasthan": "Sandy",
    # Mountain / Forest
    "Himachal Pradesh": "Mountain",
    "Uttarakhand": "Mountain",
    "Jammu and Kashmir": "Mountain",
    "Sikkim": "Mountain",
    "Arunachal Pradesh": "Mountain",
    "Meghalaya": "Mountain",
    "Nagaland": "Mountain",
    "Manipur": "Mountain",
    "Mizoram": "Mountain",
    "Tripura": "Mountain",
}

SOIL_DETAILS = {
    "Black": {
        "displayName": "Black (Regur)",
        "desc": "Rich mineral black soil formed from Deccan basalt. Excellent moisture retention, cracks in dry season.",
        "ph": "7.5 – 8.5",
        "irrigation": "Low (every 8–12 days)",
        "fertilizer": "Potassium-rich + Lime to balance pH",
        "waterRetention": 90,
        "crops": ["Cotton", "Soybean", "Sunflower", "Sorghum", "Wheat"],
    },
    "Alluvial": {
        "displayName": "Alluvial (Loamy)",
        "desc": "Deposited by rivers, highly fertile and rich in potash. The backbone of Indian agriculture.",
        "ph": "6.5 – 7.5",
        "irrigation": "Moderate (every 4–6 days)",
        "fertilizer": "Balanced NPK (10-10-10) + Organic matter",
        "waterRetention": 75,
        "crops": ["Wheat", "Rice", "Sugarcane", "Maize", "Pulses"],
    },
    "Red": {
        "displayName": "Red Laterite",
        "desc": "Iron-rich red soil, moderately fertile. Needs organic input and adequate irrigation.",
        "ph": "5.5 – 6.5",
        "irrigation": "Frequent (every 3–5 days)",
        "fertilizer": "Organic compost + Nitrogen & Phosphorus",
        "waterRetention": 45,
        "crops": ["Groundnut", "Millet", "Tobacco", "Potato", "Ragi"],
    },
    "Sandy": {
        "displayName": "Sandy (Arid)",
        "desc": "Low nutrients and water retention. Requires frequent irrigation and soil conditioning.",
        "ph": "7.0 – 8.5",
        "irrigation": "Very Frequent (every 2–3 days)",
        "fertilizer": "Heavy organic compost + Drip fertigation",
        "waterRetention": 25,
        "crops": ["Bajra", "Guar", "Cluster Bean", "Sesame", "Moong"],
    },
    "Laterite": {
        "displayName": "Laterite",
        "desc": "Acidic, leached of nutrients by heavy rainfall but supports plantation crops well.",
        "ph": "4.5 – 6.0",
        "irrigation": "Moderate-High (every 3–5 days)",
        "fertilizer": "Lime + Organic compost + Micronutrients",
        "waterRetention": 55,
        "crops": ["Cashew", "Coconut", "Rubber", "Tea", "Coffee"],
    },
    "Mountain": {
        "displayName": "Mountain / Forest",
        "desc": "Thin, humus-rich acidic soil on slopes. Good for horticulture and temperate crops.",
        "ph": "5.0 – 6.5",
        "irrigation": "Low-Moderate (relies on rainfall)",
        "fertilizer": "Organic compost + Slow-release NPK",
        "waterRetention": 60,
        "crops": ["Apple", "Pear", "Potato", "Ginger", "Cardamom"],
    },
}

def reverse_geocode(lat: float, lon: float) -> dict:
    """Reverse geocode lat/lon to state/city using Nominatim."""
    url = f"https://nominatim.openstreetmap.org/reverse?lat={lat}&lon={lon}&format=json"
    req = urllib.request.Request(url, headers={"User-Agent": "SmartCropAdvisory/1.0"})
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=6) as res:
            data = json.loads(res.read().decode())
            address = data.get("address", {})
            state = address.get("state", "")
            city = (address.get("city")
                    or address.get("town")
                    or address.get("village")
                    or "")
            district = address.get("county") or address.get("district") or ""
            return {"state": state, "city": city, "district": district}
    except Exception as e:
        print(f"Reverse geocode error: {e}")
        return {"state": "", "city": "", "district": ""}

# Simple in-memory cache to save AI quota
SOIL_CACHE = {}

@app.get("/api/soil")
async def get_soil(lat: float, lon: float):
    import re
    geo = reverse_geocode(lat, lon)
    state = geo.get("state", "")
    city = geo.get("city", "")
    district = geo.get("district", "")
    
    # Create a unique key for caching based on location
    cache_key = f"{district or city}_{state}".lower().strip()
    if cache_key in SOIL_CACHE:
        return SOIL_CACHE[cache_key]

    # Match state to soil type (fuzzy)
    soil_type = "Alluvial"  # default
    for key, val in STATE_SOIL_MAP.items():
        if key.lower() in state.lower():
            soil_type = val
            break

    details = SOIL_DETAILS.get(soil_type, SOIL_DETAILS["Alluvial"])
    location_label = ", ".join(filter(None, [district or city, state])) or "your region"

    # Gemini AI suggestions with multi-model retry (to bypass single-model quota)
    ai_suggestions = []
    MODELS_TO_TRY = ['gemini-2.0-flash', 'gemini-2.0-flash-lite', 'gemini-flash-latest', 'gemini-pro-latest', 'gemini-2.5-flash']
    
    prompt = (
        f"You are an Indian agricultural expert. The farmer is located in {location_label} "
        f"with {details['displayName']} soil (pH {details['ph']}). "
        f"Give exactly 3 short, actionable, region-specific farming tips for this soil. "
        f"Each tip must be 1 concise sentence. Number them 1, 2, 3. No markdown, no asterisks."
    )

    # Tier 1: Groq (for instant suggestions)
    if groq_client:
        try:
            print("-> Groq Soil Detection: ✅")
            completion = groq_client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama-3.3-70b-versatile",
                max_tokens=256
            )
            raw = completion.choices[0].message.content.strip()
            lines = [l.strip() for l in raw.split("\n") if l.strip()]
            for line in lines:
                clean = re.sub(r'^\d+\.\s*', '', line)
                if clean:
                    ai_suggestions.append(clean)
            ai_suggestions = ai_suggestions[:3]
        except Exception as e:
            print(f"Groq Soil Error: {e}")

    # Tier 2: Gemini Cycler (Fallback)
    if not ai_suggestions:
        if GEMINI_API_KEY:
            for model_name in MODELS_TO_TRY:
                try:
                    model = genai.GenerativeModel(model_name)
                    resp = model.generate_content(prompt)
                    raw = resp.text.strip()
                    lines = [l.strip() for l in raw.split("\n") if l.strip()]
                    for line in lines:
                        clean = re.sub(r'^\d+\.\s*', '', line)
                        if clean:
                            ai_suggestions.append(clean)
                    ai_suggestions = ai_suggestions[:3]
                    if ai_suggestions:
                        break # Success!
                except Exception as e:
                    if "429" in str(e):
                        continue # Try next model
                    else:
                        print(f"Soil AI Error ({model_name}): {e}")
                        break

    if not ai_suggestions:
        ai_suggestions = [
            f"Apply {details['fertilizer']} before sowing for best results.",
            f"Follow irrigation schedule: {details['irrigation']}.",
            f"Best crops for your soil: {', '.join(details['crops'][:3])}.",
        ]

    result = {
        "soilType": soil_type,
        "displayName": details["displayName"],
        "state": state,
        "district": district,
        "city": city,
        "locationLabel": location_label,
        "desc": details["desc"],
        "ph": details["ph"],
        "irrigation": details["irrigation"],
        "fertilizer": details["fertilizer"],
        "waterRetention": details["waterRetention"],
        "crops": details["crops"],
        "aiSuggestions": ai_suggestions,
    }
    
    # Save to cache if we got valid AI suggestions or if it's the first hit
    if cache_key:
        SOIL_CACHE[cache_key] = result
        
    return result
