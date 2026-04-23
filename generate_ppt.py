from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Colors
GREEN = RGBColor(0x2E, 0x7D, 0x32)
DARK_GREEN = RGBColor(0x1B, 0x5E, 0x20)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x21, 0x21, 0x21)
GRAY = RGBColor(0x75, 0x75, 0x75)
LIGHT_BG = RGBColor(0xF1, 0xF8, 0xE9)
ACCENT = RGBColor(0x43, 0xA0, 0x47)
ORANGE = RGBColor(0xF5, 0x7C, 0x00)
BLUE = RGBColor(0x15, 0x65, 0xC0)

def add_bg(slide, color=LIGHT_BG):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, left, top, w, h, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_text_box(slide, left, top, w, h, text, size=18, color=BLACK, bold=False, align=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(left, top, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.alignment = align
    return tf

def add_bullet_slide(slide, items, left, top, w, h, size=16, color=BLACK):
    txBox = slide.shapes.add_textbox(left, top, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.space_after = Pt(8)
        p.level = 0
    return tf

# ===================== SLIDE 1: TITLE =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, RGBColor(0x1B, 0x5E, 0x20))
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), RGBColor(0x0D, 0x47, 0x0A))
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8),
             "CODEC TECHNOLOGIES", 20, WHITE, True, PP_ALIGN.LEFT)
add_text_box(slide, Inches(1), Inches(2.2), Inches(11), Inches(1.2),
             "🌱 Smart Crop Advisory System", 44, WHITE, True, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(3.5), Inches(11), Inches(0.8),
             "AI-Powered Agricultural Decision Support Platform", 22, RGBColor(0xA5, 0xD6, 0xA7), False, PP_ALIGN.CENTER)
add_rect(slide, Inches(5.5), Inches(4.5), Inches(2.3), Inches(0.05), RGBColor(0x66, 0xBB, 0x6A))
add_text_box(slide, Inches(1), Inches(5.0), Inches(11), Inches(0.6),
             "Internship Project Report", 20, RGBColor(0xC8, 0xE6, 0xC9), False, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(5.8), Inches(11), Inches(0.6),
             "Submitted by: [Your Name]  |  Roll No: [Your Roll No]", 16, RGBColor(0xA5, 0xD6, 0xA7), False, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(6.3), Inches(11), Inches(0.6),
             "Under the guidance of Codec Technologies  |  April 2026", 14, RGBColor(0x81, 0xC7, 0x84), False, PP_ALIGN.CENTER)

# ===================== SLIDE 2: TABLE OF CONTENTS =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "📋 Table of Contents", 32, WHITE, True, PP_ALIGN.LEFT)
contents = [
    "1.  Introduction & Problem Statement",
    "2.  About Codec Technologies",
    "3.  Project Objectives",
    "4.  System Architecture & Tech Stack",
    "5.  Key Features & Modules",
    "6.  AI / ML Components",
    "7.  API Integrations",
    "8.  Screenshots & Demo",
    "9.  Challenges & Learnings",
    "10. Conclusion & Future Scope",
]
add_bullet_slide(slide, contents, Inches(2), Inches(1.8), Inches(9), Inches(5), 20, BLACK)

# ===================== SLIDE 3: INTRODUCTION =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "1. Introduction & Problem Statement", 32, WHITE, True)
points = [
    "➤  70% of India's rural population depends on agriculture for livelihood",
    "➤  Small & marginal farmers lack access to real-time weather, soil & market data",
    "➤  Crop diseases cause up to 30% yield loss due to late detection",
    "➤  Language barriers & low digital literacy limit tech adoption",
    "",
    "💡 Solution: A mobile-first, AI-powered Smart Crop Advisory System that provides:",
    "     •  Real-time weather alerts & farming suggestions",
    "     •  AI-based plant disease detection via leaf image scanning",
    "     •  Live mandi (market) prices from Government APIs",
    "     •  GPS-based soil profiling with AI recommendations",
    "     •  AI chatbot with voice input/output for low-literate users",
]
add_bullet_slide(slide, points, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5), 17, BLACK)

# ===================== SLIDE 4: ABOUT CODEC TECHNOLOGIES =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "2. About Codec Technologies", 32, WHITE, True)
points = [
    "🏢  Codec Technologies is an IT services and software development company",
    "🎯  Specializes in AI/ML, Web Development, and Mobile Applications",
    "📚  Provides hands-on internship programs for engineering students",
    "",
    "Internship Details:",
    "     •  Role: Full-Stack AI/ML Development Intern",
    "     •  Duration: Project-based internship",
    "     •  Domain: Agriculture Technology (AgriTech)",
    "     •  Deliverable: End-to-end Smart Crop Advisory System",
    "",
    "Key Skills Developed:",
    "     •  React.js Frontend Development",
    "     •  FastAPI Backend Engineering",
    "     •  AI/ML Integration (Groq Llama 3.3, Google Gemini)",
    "     •  REST API Design & Third-party API Integration",
]
add_bullet_slide(slide, points, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5), 17, BLACK)

# ===================== SLIDE 5: OBJECTIVES =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "3. Project Objectives", 32, WHITE, True)
points = [
    "✅  Build a mobile-responsive web app for real-time agricultural advisory",
    "✅  Integrate AI chatbot (Groq Llama 3.3 + Gemini) for farmer Q&A",
    "✅  Implement plant disease detection using computer vision (HSV color analysis)",
    "✅  Fetch live weather data using Open-Meteo API with GPS geolocation",
    "✅  Display real-time mandi prices from Government of India Open Data API",
    "✅  Auto-detect soil type based on GPS location & Indian state mapping",
    "✅  Provide AI-generated soil-specific farming suggestions",
    "✅  Support voice input (Speech Recognition) & voice output (TTS)",
    "✅  Design a premium dark-mode glassmorphism UI for modern UX",
]
add_bullet_slide(slide, points, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5), 18, BLACK)

# ===================== SLIDE 6: ARCHITECTURE =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "4. System Architecture & Tech Stack", 32, WHITE, True)

# Frontend box
add_rect(slide, Inches(0.8), Inches(1.6), Inches(3.5), Inches(2.8), RGBColor(0xE3, 0xF2, 0xFD))
add_text_box(slide, Inches(0.9), Inches(1.7), Inches(3.3), Inches(0.5), "🖥️ Frontend", 22, BLUE, True, PP_ALIGN.CENTER)
fp = ["• React.js + Vite", "• Glassmorphism CSS", "• Speech Recognition API", "• Responsive Design"]
add_bullet_slide(slide, fp, Inches(1.0), Inches(2.3), Inches(3.1), Inches(2), 15, BLACK)

# Backend box
add_rect(slide, Inches(4.9), Inches(1.6), Inches(3.5), Inches(2.8), RGBColor(0xE8, 0xF5, 0xE9))
add_text_box(slide, Inches(5.0), Inches(1.7), Inches(3.3), Inches(0.5), "⚙️ Backend", 22, GREEN, True, PP_ALIGN.CENTER)
bp = ["• Python FastAPI", "• REST API Architecture", "• CORS Middleware", "• PIL Image Processing"]
add_bullet_slide(slide, bp, Inches(5.1), Inches(2.3), Inches(3.1), Inches(2), 15, BLACK)

# AI box
add_rect(slide, Inches(9.0), Inches(1.6), Inches(3.5), Inches(2.8), RGBColor(0xFF, 0xF3, 0xE0))
add_text_box(slide, Inches(9.1), Inches(1.7), Inches(3.3), Inches(0.5), "🤖 AI / ML Layer", 22, ORANGE, True, PP_ALIGN.CENTER)
ap = ["• Groq Llama 3.3 70B", "• Google Gemini 2.0 Flash", "• HSV Color Analysis", "• Multi-tier AI Fallback"]
add_bullet_slide(slide, ap, Inches(9.2), Inches(2.3), Inches(3.1), Inches(2), 15, BLACK)

# APIs box
add_rect(slide, Inches(0.8), Inches(4.8), Inches(11.7), Inches(2.2), RGBColor(0xFC, 0xE4, 0xEC))
add_text_box(slide, Inches(0.9), Inches(4.9), Inches(11.5), Inches(0.5), "🌐 External APIs & Services", 22, RGBColor(0xC6, 0x28, 0x28), True, PP_ALIGN.CENTER)
ext = [
    "Open-Meteo (Weather)  |  data.gov.in (Mandi Prices)  |  Nominatim/OSM (Reverse Geocode)  |  ipapi.co (IP Geolocation)",
    "Architecture: Client → React Frontend → FastAPI Backend → AI Models + External APIs → JSON Response"
]
add_bullet_slide(slide, ext, Inches(1.2), Inches(5.5), Inches(11), Inches(1.3), 16, BLACK)

# ===================== SLIDE 7: KEY FEATURES =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "5. Key Features & Modules", 32, WHITE, True)

features = [
    ("🌤️ Real-Time Weather", "GPS-based weather from Open-Meteo API with farming suggestions, alerts for rain/wind/heat"),
    ("📈 Live Mandi Prices", "Fetches commodity prices from data.gov.in API with search functionality"),
    ("🌱 Smart Soil Profiling", "Auto-detects soil type by GPS → State mapping, shows pH, irrigation, fertilizer, best crops"),
    ("🦠 Disease Scanner", "Upload leaf photo → HSV color analysis → Detects Early Blight, Late Blight, Powdery Mildew, etc."),
    ("🤖 AI Chatbot", "Groq Llama 3.3 + Gemini multi-tier fallback, voice input/output, agricultural Q&A"),
    ("🎨 Premium UI", "Dark-mode glassmorphism, micro-animations, responsive mobile-first design"),
]

for i, (title, desc) in enumerate(features):
    row = i // 2
    col = i % 2
    x = Inches(0.8 + col * 6.2)
    y = Inches(1.6 + row * 1.8)
    add_rect(slide, x, y, Inches(5.8), Inches(1.5), RGBColor(0xF1, 0xF8, 0xE9))
    add_text_box(slide, Inches(0.9 + col * 6.2), y + Emu(Inches(0.15).emu), Inches(5.5), Inches(0.4), title, 18, DARK_GREEN, True)
    add_text_box(slide, Inches(0.9 + col * 6.2), y + Emu(Inches(0.6).emu), Inches(5.5), Inches(0.8), desc, 14, GRAY)

# ===================== SLIDE 8: AI/ML COMPONENTS =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "6. AI / ML Components", 32, WHITE, True)
points = [
    "🧠 Multi-Tier AI Architecture:",
    "     Tier 1 → Groq (Llama 3.3 70B Versatile) — Ultra-fast inference (~200ms)",
    "     Tier 2 → Google Gemini (2.0 Flash, Flash-Lite, Pro) — Fallback cycler",
    "     Tier 3 → Hardcoded expert responses — Offline safety net",
    "",
    "🔬 Disease Detection Algorithm (Computer Vision):",
    "     •  Reads uploaded leaf image using PIL (Python Imaging Library)",
    "     •  Converts each pixel from RGB → HSV color space",
    "     •  Classifies pixels: Green, Yellow, Brown, White, Dark",
    "     •  Decision logic based on percentage thresholds:",
    "         – Green > 60% → Healthy",
    "         – White > 18% & low saturation → Powdery Mildew",
    "         – Dark > 20% & Brown > 10% → Late Blight",
    "         – Brown > 15% & Yellow > 8% → Early Blight",
    "         – Yellow > 20% → Nutrient Deficiency (Chlorosis)",
]
add_bullet_slide(slide, points, Inches(0.8), Inches(1.5), Inches(11.5), Inches(5.5), 16, BLACK)

# ===================== SLIDE 9: API INTEGRATIONS =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "7. API Integrations", 32, WHITE, True)
points = [
    "🌤️ Open-Meteo Weather API:",
    "     •  Free, no API key required  •  Returns temperature, humidity, wind, precipitation",
    "     •  WMO weather codes mapped to conditions (Sunny/Cloudy/Rain/Thunderstorm)",
    "",
    "📊 Government of India Mandi Prices API (data.gov.in):",
    "     •  Real-time commodity prices from mandis across India",
    "     •  Filterable by crop name  •  Shows market, state, arrival date, modal price",
    "",
    "🗺️ Nominatim / OpenStreetMap Reverse Geocoding:",
    "     •  Converts GPS coordinates → State, City, District",
    "     •  Used for soil type auto-detection by Indian state",
    "",
    "📍 IP Geolocation (ipapi.co):",
    "     •  Fallback when GPS is denied  •  Provides approximate lat/lon from IP",
    "",
    "🤖 AI APIs: Groq Cloud (Llama 3.3) + Google Generative AI (Gemini)",
]
add_bullet_slide(slide, points, Inches(0.8), Inches(1.5), Inches(11.5), Inches(5.5), 16, BLACK)

# ===================== SLIDE 10: SCREENSHOTS =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "8. Screenshots & Demo", 32, WHITE, True)
add_text_box(slide, Inches(1), Inches(1.8), Inches(11), Inches(0.6),
             "[Insert screenshots of the application here]", 20, GRAY, False, PP_ALIGN.CENTER)

# Placeholder boxes for screenshots
labels = ["Dashboard - Weather & Prices", "Soil Profile (Auto-Detected)", "Disease Scanner", "AI Chatbot"]
for i, label in enumerate(labels):
    col = i % 4
    x = Inches(0.6 + col * 3.15)
    y = Inches(2.6)
    add_rect(slide, x, y, Inches(2.9), Inches(3.8), RGBColor(0xEE, 0xEE, 0xEE))
    add_text_box(slide, x, y + Emu(Inches(1.5).emu), Inches(2.9), Inches(0.8),
                 "📷\n" + label, 13, GRAY, False, PP_ALIGN.CENTER)

# ===================== SLIDE 11: CHALLENGES & LEARNINGS =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "9. Challenges & Learnings", 32, WHITE, True)

# Challenges
add_rect(slide, Inches(0.8), Inches(1.6), Inches(5.8), Inches(5), RGBColor(0xFF, 0xEB, 0xEE))
add_text_box(slide, Inches(0.9), Inches(1.7), Inches(5.6), Inches(0.5), "⚠️ Challenges Faced", 22, RGBColor(0xC6, 0x28, 0x28), True)
ch = [
    "• Gemini API quota limits (429 errors) during peak hours",
    "• CORS configuration between React & FastAPI",
    "• GPS permission handling across browsers",
    "• Accurate disease detection without deep learning model",
    "• Handling offline/fallback scenarios gracefully",
]
add_bullet_slide(slide, ch, Inches(1.0), Inches(2.4), Inches(5.4), Inches(4), 15, BLACK)

# Learnings
add_rect(slide, Inches(7.0), Inches(1.6), Inches(5.8), Inches(5), RGBColor(0xE8, 0xF5, 0xE9))
add_text_box(slide, Inches(7.1), Inches(1.7), Inches(5.6), Inches(0.5), "📚 Key Learnings", 22, GREEN, True)
lr = [
    "• Multi-tier AI fallback architecture design",
    "• Full-stack development (React + FastAPI)",
    "• Working with government & weather APIs",
    "• Computer vision basics (HSV color space)",
    "• Responsive UI with glassmorphism CSS",
    "• Real-world software engineering practices",
]
add_bullet_slide(slide, lr, Inches(7.2), Inches(2.4), Inches(5.4), Inches(4), 15, BLACK)

# ===================== SLIDE 12: CONCLUSION =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), DARK_GREEN)
add_text_box(slide, Inches(0.5), Inches(0.2), Inches(12), Inches(0.8), "10. Conclusion & Future Scope", 32, WHITE, True)
points = [
    "✅ Conclusion:",
    "     •  Successfully built a full-stack AI-powered agricultural advisory system",
    "     •  Integrates real-time data from 5+ external APIs and 2 AI providers",
    "     •  Provides actionable insights: weather alerts, soil tips, disease diagnosis, market prices",
    "     •  Premium mobile-first UI with voice accessibility for rural farmers",
    "",
    "🚀 Future Scope:",
    "     •  Train a CNN (ResNet/EfficientNet) for more accurate disease detection",
    "     •  Add multilingual support (Hindi, Telugu, Tamil, etc.)",
    "     •  Integrate IoT sensors for real-time soil moisture & pH monitoring",
    "     •  Add crop yield prediction using historical data & ML",
    "     •  Deploy on cloud (AWS/GCP) for public access",
    "     •  Push notifications for weather alerts via SMS/WhatsApp",
]
add_bullet_slide(slide, points, Inches(0.8), Inches(1.5), Inches(11.5), Inches(5.5), 17, BLACK)

# ===================== SLIDE 13: THANK YOU =====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, DARK_GREEN)
add_text_box(slide, Inches(1), Inches(2.0), Inches(11), Inches(1.2),
             "🙏 Thank You!", 48, WHITE, True, PP_ALIGN.CENTER)
add_rect(slide, Inches(5.5), Inches(3.3), Inches(2.3), Inches(0.05), RGBColor(0x66, 0xBB, 0x6A))
add_text_box(slide, Inches(1), Inches(3.8), Inches(11), Inches(0.8),
             "Smart Crop Advisory System — Internship at Codec Technologies", 20, RGBColor(0xA5, 0xD6, 0xA7), False, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(4.8), Inches(11), Inches(0.6),
             "Submitted by: [Your Name]", 18, WHITE, False, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(5.3), Inches(11), Inches(0.6),
             "Roll No: [Your Roll No]  |  Department: [Your Dept]", 16, RGBColor(0xC8, 0xE6, 0xC9), False, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(6.0), Inches(11), Inches(0.6),
             "Questions & Discussion", 16, RGBColor(0x81, 0xC7, 0x84), False, PP_ALIGN.CENTER)

# Save
output_path = os.path.expanduser("~/Desktop/Smart_Crop_Advisory_Internship_PPT.pptx")
prs.save(output_path)
print(f"✅ Presentation saved to: {output_path}")
print(f"   Total slides: {len(prs.slides)}")
