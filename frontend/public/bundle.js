// src/main.jsx
import React4 from "react";
import ReactDOM from "react-dom/client";

// src/App.jsx
import { useState as useState4 } from "react";

// src/components/Dashboard.jsx
import React, { useState, useEffect } from "react";
import { jsx, jsxs } from "react/jsx-runtime";
function Dashboard() {
  const [weather, setWeather] = useState(null);
  const [marketPrices, setMarketPrices] = useState([]);
  const [searchQuery, setSearchQuery] = useState("");
  const [loadingPrices, setLoadingPrices] = useState(true);
  const [soilType, setSoilType] = useState("Loamy");
  const getSoilInfo = () => {
    const soilData = {
      Loamy: {
        desc: "Excellent drainage and nutrient retention. The most fertile and versatile soil.",
        crops: ["Wheat", "Sugarcane", "Cotton", "Vegetables"],
        ph: "6.0 \u2013 7.0",
        irrigation: "Moderate (every 4\u20135 days)",
        fertilizer: "Balanced NPK (10-10-10)",
        waterRetention: 80
      },
      Clay: {
        desc: "High water retention but poor drainage. Can become waterlogged easily.",
        crops: ["Rice", "Cabbage", "Jute", "Sugarcane"],
        ph: "6.5 \u2013 7.5",
        irrigation: "Light (every 7\u20139 days)",
        fertilizer: "High Phosphorus (P-rich)",
        waterRetention: 95
      },
      Sandy: {
        desc: "Drains quickly with low nutrient retention. Needs frequent watering.",
        crops: ["Groundnut", "Carrot", "Potato", "Melon"],
        ph: "5.5 \u2013 6.5",
        irrigation: "Frequent (every 2\u20133 days)",
        fertilizer: "Organic compost + Nitrogen-rich",
        waterRetention: 30
      },
      Black: {
        desc: "Rich in minerals and high moisture retention. Cracks in dry weather.",
        crops: ["Cotton", "Soybean", "Sunflower", "Sorghum"],
        ph: "7.5 \u2013 8.5",
        irrigation: "Low (every 8\u201312 days)",
        fertilizer: "Potassium-rich + Lime",
        waterRetention: 90
      },
      Silt: {
        desc: "Fertile and soft. Retains moisture well but compacts under heavy rain.",
        crops: ["Wheat", "Maize", "Grasses", "Oilseeds"],
        ph: "6.0 \u2013 7.0",
        irrigation: "Moderate (every 5\u20136 days)",
        fertilizer: "Organic matter + NPK",
        waterRetention: 70
      }
    };
    return soilData[soilType] || soilData["Loamy"];
  };
  useEffect(() => {
    const fetchWeather = (lat, lon) => {
      fetch(`http://127.0.0.1:8000/api/weather?lat=${lat}&lon=${lon}`).then((res) => res.json()).then((data) => setWeather(data)).catch((err) => console.error(err));
    };
    if ("geolocation" in navigator) {
      navigator.geolocation.getCurrentPosition(
        (position) => fetchWeather(position.coords.latitude, position.coords.longitude),
        (error) => {
          console.warn("Location access denied, using default.", error);
          fetchWeather(28.6139, 77.209);
        }
      );
    } else {
      fetchWeather(28.6139, 77.209);
    }
  }, []);
  useEffect(() => {
    const handler = setTimeout(() => {
      setLoadingPrices(true);
      const url = searchQuery ? `http://127.0.0.1:8000/api/prices?q=${searchQuery}` : `http://127.0.0.1:8000/api/prices`;
      fetch(url).then((res) => res.json()).then((data) => {
        setMarketPrices(data.prices || []);
        setLoadingPrices(false);
      }).catch((err) => {
        console.error(err);
        setLoadingPrices(false);
      });
    }, 500);
    return () => clearTimeout(handler);
  }, [searchQuery]);
  return /* @__PURE__ */ jsxs("div", { className: "dashboard animate-enter", children: [
    /* @__PURE__ */ jsx("h2", { className: "greeting", children: "Hello, Farmer \u{1F9D1}\u200D\u{1F33E}" }),
    /* @__PURE__ */ jsx("p", { className: "subtitle", children: "Here is your farm overview for today." }),
    /* @__PURE__ */ jsxs("div", { className: "widgets-grid", children: [
      /* @__PURE__ */ jsxs("div", { className: "widget weather-widget glass delay-100", children: [
        /* @__PURE__ */ jsx("h3", { children: "\u{1F324}\uFE0F Weather" }),
        weather ? /* @__PURE__ */ jsxs("div", { className: "weather-data", children: [
          /* @__PURE__ */ jsxs("div", { className: "temp", children: [
            weather.temperature,
            "\xB0C"
          ] }),
          /* @__PURE__ */ jsxs("div", { className: "metrics-grid", children: [
            /* @__PURE__ */ jsxs("div", { className: "metric-item", children: [
              /* @__PURE__ */ jsx("span", { className: "metric-icon", children: "\u{1F4A7}" }),
              /* @__PURE__ */ jsx("span", { className: "metric-label", children: "Humidity" }),
              /* @__PURE__ */ jsxs("span", { className: "metric-value", children: [
                weather.humidity,
                "%"
              ] })
            ] }),
            /* @__PURE__ */ jsxs("div", { className: "metric-item", children: [
              /* @__PURE__ */ jsx("span", { className: "metric-icon", children: "\u{1F327}\uFE0F" }),
              /* @__PURE__ */ jsx("span", { className: "metric-label", children: "Rain" }),
              /* @__PURE__ */ jsxs("span", { className: "metric-value", children: [
                weather.precipitation ?? 0,
                " mm"
              ] })
            ] }),
            /* @__PURE__ */ jsxs("div", { className: "metric-item", children: [
              /* @__PURE__ */ jsx("span", { className: "metric-icon", children: "\u{1F4A8}" }),
              /* @__PURE__ */ jsx("span", { className: "metric-label", children: "Wind" }),
              /* @__PURE__ */ jsxs("span", { className: "metric-value", children: [
                weather.wind_speed ?? 0,
                " km/h"
              ] })
            ] })
          ] }),
          weather.alert && /* @__PURE__ */ jsxs("div", { className: "alert-badge", children: [
            "\u26A0\uFE0F ",
            weather.alert
          ] }),
          weather.suggestions && weather.suggestions.length > 0 && /* @__PURE__ */ jsx("div", { style: { marginTop: "0.75rem" }, children: weather.suggestions.map((s, i) => /* @__PURE__ */ jsxs("div", { className: "alert-badge", style: { marginTop: "0.5rem" }, children: [
            "\u{1F4A1} ",
            s
          ] }, i)) })
        ] }) : /* @__PURE__ */ jsx("p", { style: { color: "var(--text-muted)" }, children: "Loading weather..." })
      ] }),
      /* @__PURE__ */ jsxs("div", { className: "widget prices-widget glass delay-200", children: [
        /* @__PURE__ */ jsx("h3", { children: "\u{1F4C8} Live Mandi Prices" }),
        /* @__PURE__ */ jsx(
          "input",
          {
            type: "text",
            placeholder: "Search crops... (e.g. Tomato)",
            value: searchQuery,
            onChange: (e) => setSearchQuery(e.target.value),
            className: "search-input"
          }
        ),
        loadingPrices ? /* @__PURE__ */ jsx("p", { style: { fontSize: "0.9rem", color: "var(--text-muted)" }, children: "Searching markets..." }) : /* @__PURE__ */ jsx("div", { style: { maxHeight: "220px", overflowY: "auto" }, children: /* @__PURE__ */ jsx("ul", { children: marketPrices.length > 0 ? marketPrices.map((item, idx) => /* @__PURE__ */ jsxs("li", { children: [
          /* @__PURE__ */ jsxs("div", { style: { display: "flex", justifyContent: "space-between", alignItems: "center" }, children: [
            /* @__PURE__ */ jsx("strong", { children: item.commodity }),
            /* @__PURE__ */ jsxs("span", { children: [
              "\u20B9",
              item.modal_price,
              " /q"
            ] })
          ] }),
          /* @__PURE__ */ jsxs("div", { style: { fontSize: "0.75rem", color: "var(--text-muted)", marginTop: "2px" }, children: [
            item.market,
            item.state ? `, ${item.state}` : "",
            " \u2022 ",
            item.arrival_date || "Today"
          ] })
        ] }, idx)) : /* @__PURE__ */ jsx("p", { style: { fontSize: "0.9rem", color: "var(--text-muted)" }, children: "No current records found. Try searching by crop name." }) }) })
      ] }),
      /* @__PURE__ */ jsxs("div", { className: "widget soil-widget glass delay-300", children: [
        /* @__PURE__ */ jsx("h3", { children: "\u{1F331} Soil Profile" }),
        /* @__PURE__ */ jsxs(
          "select",
          {
            value: soilType,
            onChange: (e) => setSoilType(e.target.value),
            className: "soil-select",
            children: [
              /* @__PURE__ */ jsx("option", { value: "Loamy", children: "Loamy Soil" }),
              /* @__PURE__ */ jsx("option", { value: "Clay", children: "Clay Soil" }),
              /* @__PURE__ */ jsx("option", { value: "Sandy", children: "Sandy Soil" }),
              /* @__PURE__ */ jsx("option", { value: "Black", children: "Black Soil" }),
              /* @__PURE__ */ jsx("option", { value: "Silt", children: "Silt Soil" })
            ]
          }
        ),
        (() => {
          const info = getSoilInfo();
          return /* @__PURE__ */ jsxs("div", { children: [
            /* @__PURE__ */ jsx("p", { className: "soil-desc", children: info.desc }),
            /* @__PURE__ */ jsxs("div", { className: "soil-stat-grid", children: [
              /* @__PURE__ */ jsxs("div", { className: "soil-stat", children: [
                /* @__PURE__ */ jsx("span", { className: "soil-stat-label", children: "\u{1F9EA} pH Range" }),
                /* @__PURE__ */ jsx("span", { className: "soil-stat-value", children: info.ph })
              ] }),
              /* @__PURE__ */ jsxs("div", { className: "soil-stat", children: [
                /* @__PURE__ */ jsx("span", { className: "soil-stat-label", children: "\u{1F4A7} Irrigation" }),
                /* @__PURE__ */ jsx("span", { className: "soil-stat-value", children: info.irrigation })
              ] }),
              /* @__PURE__ */ jsxs("div", { className: "soil-stat", children: [
                /* @__PURE__ */ jsx("span", { className: "soil-stat-label", children: "\u{1F33F} Fertilizer" }),
                /* @__PURE__ */ jsx("span", { className: "soil-stat-value", children: info.fertilizer })
              ] })
            ] }),
            /* @__PURE__ */ jsxs("div", { className: "soil-moisture-bar", children: [
              /* @__PURE__ */ jsxs("div", { className: "soil-moisture-label", children: [
                /* @__PURE__ */ jsx("span", { children: "\u{1F4A6} Water Retention" }),
                /* @__PURE__ */ jsxs("span", { children: [
                  info.waterRetention,
                  "%"
                ] })
              ] }),
              /* @__PURE__ */ jsx("div", { className: "moisture-track", children: /* @__PURE__ */ jsx("div", { className: "moisture-fill", style: { width: `${info.waterRetention}%` } }) })
            ] }),
            /* @__PURE__ */ jsxs("div", { className: "soil-crops", children: [
              /* @__PURE__ */ jsx("p", { className: "soil-stat-label", style: { marginBottom: "0.5rem" }, children: "\u{1F33E} Best Crops" }),
              /* @__PURE__ */ jsx("div", { className: "crop-tags", children: info.crops.map((crop, i) => /* @__PURE__ */ jsx("span", { className: "crop-tag", children: crop }, i)) })
            ] })
          ] });
        })()
      ] })
    ] })
  ] });
}

// src/components/Chatbot.jsx
import React2, { useState as useState2, useRef, useEffect as useEffect2 } from "react";
import { jsx as jsx2, jsxs as jsxs2 } from "react/jsx-runtime";
function Chatbot() {
  const [messages, setMessages] = useState2([{ sender: "bot", text: "Hello! I am your Smart Advisory Assistant. How can I help you today?" }]);
  const [input, setInput] = useState2("");
  const [isListening, setIsListening] = useState2(false);
  const messagesEndRef = useRef(null);
  const recognitionRef = useRef(null);
  useEffect2(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);
  useEffect2(() => {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (SpeechRecognition) {
      const recognition = new SpeechRecognition();
      recognition.continuous = false;
      recognition.interimResults = false;
      recognition.lang = "en-US";
      recognition.onresult = (event) => {
        const text = event.results[0][0].transcript;
        setInput(text);
        setIsListening(false);
      };
      recognition.onerror = () => setIsListening(false);
      recognition.onend = () => setIsListening(false);
      recognitionRef.current = recognition;
    }
  }, []);
  const toggleListen = () => {
    if (isListening) {
      recognitionRef.current?.stop();
      setIsListening(false);
    } else {
      recognitionRef.current?.start();
      setIsListening(true);
    }
  };
  const handleSend = async () => {
    if (!input.trim())
      return;
    const newMsg = { sender: "user", text: input };
    setMessages((prev) => [...prev, newMsg]);
    setInput("");
    try {
      const res = await fetch("http://127.0.0.1:8000/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: newMsg.text, language: "en" })
      });
      const data = await res.json();
      setMessages((prev) => [...prev, { sender: "bot", text: data.reply }]);
      const utterance = new SpeechSynthesisUtterance(data.reply);
      window.speechSynthesis.speak(utterance);
    } catch (error) {
      setMessages((prev) => [...prev, { sender: "bot", text: "Sorry, I couldn't connect to the server." }]);
    }
  };
  return /* @__PURE__ */ jsxs2("div", { className: "chatbot-container animate-enter", children: [
    /* @__PURE__ */ jsx2("h2", { style: { color: "var(--primary-dark)", marginBottom: "1rem" }, children: "AI Advisory \u{1F399}\uFE0F" }),
    /* @__PURE__ */ jsxs2("div", { className: "chat-window glass", children: [
      /* @__PURE__ */ jsxs2("div", { className: "messages", children: [
        messages.map((msg, index) => /* @__PURE__ */ jsx2("div", { className: `message ${msg.sender}`, children: /* @__PURE__ */ jsx2("div", { className: "message-bubble", children: msg.text }) }, index)),
        /* @__PURE__ */ jsx2("div", { ref: messagesEndRef })
      ] }),
      /* @__PURE__ */ jsxs2("div", { className: "chat-input-area", children: [
        /* @__PURE__ */ jsx2(
          "button",
          {
            className: `mic-btn ${isListening ? "listening" : ""}`,
            onClick: toggleListen,
            title: "Voice Input",
            children: "\u{1F3A4}"
          }
        ),
        /* @__PURE__ */ jsx2(
          "input",
          {
            type: "text",
            value: input,
            onChange: (e) => setInput(e.target.value),
            placeholder: "Ask me anything...",
            onKeyPress: (e) => e.key === "Enter" && handleSend()
          }
        ),
        /* @__PURE__ */ jsx2("button", { className: "send-btn btn-primary", onClick: handleSend, children: "Send" })
      ] })
    ] })
  ] });
}

// src/components/Scanner.jsx
import React3, { useState as useState3 } from "react";
import { jsx as jsx3, jsxs as jsxs3 } from "react/jsx-runtime";
function Scanner() {
  const [file, setFile] = useState3(null);
  const [preview, setPreview] = useState3(null);
  const [result, setResult] = useState3(null);
  const [loading, setLoading] = useState3(false);
  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      const selected = e.target.files[0];
      setFile(selected);
      setResult(null);
      const reader = new FileReader();
      reader.onload = (x) => setPreview(x.target.result);
      reader.readAsDataURL(selected);
    }
  };
  const handleUpload = async () => {
    if (!file)
      return;
    setLoading(true);
    const formData = new FormData();
    formData.append("file", file);
    try {
      const res = await fetch("http://127.0.0.1:8000/api/disease-detection", {
        method: "POST",
        body: formData
      });
      const data = await res.json();
      setResult(data);
    } catch (error) {
      console.error("Backend request failed, using mock data for demo.");
      setTimeout(() => {
        setResult({
          disease: "Early Blight",
          confidence: 0.89,
          recommendation: "Remove affected lower leaves. Apply copper-based fungicide."
        });
        setLoading(false);
      }, 1e3);
    } finally {
      if (loading)
        setLoading(false);
    }
  };
  return /* @__PURE__ */ jsxs3("div", { className: "scanner-container animate-enter", children: [
    /* @__PURE__ */ jsx3("h2", { style: { color: "var(--primary-dark)", marginBottom: "1rem" }, children: "Disease Scanner \u{1F9A0}" }),
    /* @__PURE__ */ jsxs3("div", { className: "scanner-card glass", children: [
      /* @__PURE__ */ jsx3("p", { style: { marginBottom: "1.5rem", color: "var(--text-muted)" }, children: "Upload a picture of a plant leaf to get an AI-powered health analysis." }),
      /* @__PURE__ */ jsx3("div", { className: "upload-area", children: preview ? /* @__PURE__ */ jsxs3("div", { className: "image-preview", children: [
        /* @__PURE__ */ jsx3("img", { src: preview, alt: "Plant preview" }),
        /* @__PURE__ */ jsx3("button", { className: "remove-btn", onClick: () => {
          setFile(null);
          setPreview(null);
          setResult(null);
        }, children: "\u2715" })
      ] }) : /* @__PURE__ */ jsxs3("label", { className: "upload-label", children: [
        /* @__PURE__ */ jsx3("div", { className: "upload-icon", children: "\u{1F4F8}" }),
        /* @__PURE__ */ jsx3("span", { children: "Tap to capture or upload leaf photo" }),
        /* @__PURE__ */ jsx3("input", { type: "file", accept: "image/*", onChange: handleFileChange })
      ] }) }),
      /* @__PURE__ */ jsx3(
        "button",
        {
          className: "btn-primary scan-btn",
          disabled: !file || loading,
          onClick: handleUpload,
          children: loading ? "Analyzing..." : "Scan Now"
        }
      ),
      result && /* @__PURE__ */ jsxs3("div", { className: "result-area animate-fade-in", children: [
        /* @__PURE__ */ jsxs3("h3", { children: [
          "Result: ",
          /* @__PURE__ */ jsx3("span", { style: { color: result.disease === "Healthy" ? "var(--primary)" : "#e74c3c" }, children: result.disease })
        ] }),
        /* @__PURE__ */ jsxs3("p", { children: [
          /* @__PURE__ */ jsx3("strong", { children: "Confidence:" }),
          " ",
          (result.confidence * 100).toFixed(0),
          "%"
        ] }),
        /* @__PURE__ */ jsxs3("div", { className: "recommendation", children: [
          /* @__PURE__ */ jsx3("strong", { children: "Recommendation:" }),
          /* @__PURE__ */ jsx3("p", { children: result.recommendation })
        ] }),
        result.analysis && /* @__PURE__ */ jsxs3("div", { className: "pixel-analysis", children: [
          /* @__PURE__ */ jsx3("p", { className: "analysis-title", children: "\u{1F4CA} Pixel Analysis" }),
          [
            { label: "\u{1F7E2} Green (Healthy)", value: result.analysis.green_pct, color: "#00c853" },
            { label: "\u{1F7E1} Yellow (Chlorosis)", value: result.analysis.yellow_pct, color: "#f39c12" },
            { label: "\u{1F7EB} Brown (Blight/Spot)", value: result.analysis.brown_pct, color: "#a0522d" },
            { label: "\u2B1C White (Mildew)", value: result.analysis.white_pct, color: "#b0bec5" },
            { label: "\u2B1B Dark (Necrosis)", value: result.analysis.dark_pct, color: "#455a64" }
          ].map((item, i) => /* @__PURE__ */ jsxs3("div", { className: "analysis-row", children: [
            /* @__PURE__ */ jsx3("span", { className: "analysis-label", children: item.label }),
            /* @__PURE__ */ jsx3("div", { className: "analysis-bar-track", children: /* @__PURE__ */ jsx3("div", { className: "analysis-bar-fill", style: { width: `${Math.min(item.value, 100)}%`, background: item.color } }) }),
            /* @__PURE__ */ jsxs3("span", { className: "analysis-pct", children: [
              item.value,
              "%"
            ] })
          ] }, i))
        ] })
      ] })
    ] })
  ] });
}

// src/App.jsx
import { jsx as jsx4, jsxs as jsxs4 } from "react/jsx-runtime";
function App() {
  const [activeTab, setActiveTab] = useState4("dashboard");
  return /* @__PURE__ */ jsxs4("div", { className: "app-container", children: [
    /* @__PURE__ */ jsxs4("header", { className: "header glass", children: [
      /* @__PURE__ */ jsxs4("div", { className: "logo", children: [
        "\u{1F331} ",
        /* @__PURE__ */ jsx4("span", { children: "AgriSmart" })
      ] }),
      /* @__PURE__ */ jsx4("div", { className: "profile", children: "\u{1F464}" })
    ] }),
    /* @__PURE__ */ jsxs4("main", { className: "main-content", children: [
      activeTab === "dashboard" && /* @__PURE__ */ jsx4(Dashboard, {}),
      activeTab === "chat" && /* @__PURE__ */ jsx4(Chatbot, {}),
      activeTab === "scanner" && /* @__PURE__ */ jsx4(Scanner, {})
    ] }),
    /* @__PURE__ */ jsxs4("nav", { className: "nav-bar glass", children: [
      /* @__PURE__ */ jsxs4(
        "button",
        {
          className: `nav-item ${activeTab === "dashboard" ? "active" : ""}`,
          onClick: () => setActiveTab("dashboard"),
          children: [
            /* @__PURE__ */ jsx4("span", { className: "icon", children: "\u{1F4CA}" }),
            /* @__PURE__ */ jsx4("span", { children: "Home" })
          ]
        }
      ),
      /* @__PURE__ */ jsxs4(
        "button",
        {
          className: `nav-item ${activeTab === "chat" ? "active" : ""}`,
          onClick: () => setActiveTab("chat"),
          children: [
            /* @__PURE__ */ jsx4("span", { className: "icon", children: "\u{1F4AC}" }),
            /* @__PURE__ */ jsx4("span", { children: "Advisory" })
          ]
        }
      ),
      /* @__PURE__ */ jsxs4(
        "button",
        {
          className: `nav-item ${activeTab === "scanner" ? "active" : ""}`,
          onClick: () => setActiveTab("scanner"),
          children: [
            /* @__PURE__ */ jsx4("span", { className: "icon", children: "\u{1F4F7}" }),
            /* @__PURE__ */ jsx4("span", { children: "Scanner" })
          ]
        }
      )
    ] })
  ] });
}
var App_default = App;

// src/main.jsx
import { jsx as jsx5 } from "react/jsx-runtime";
ReactDOM.createRoot(document.getElementById("root")).render(
  /* @__PURE__ */ jsx5(React4.StrictMode, { children: /* @__PURE__ */ jsx5(App_default, {}) })
);
