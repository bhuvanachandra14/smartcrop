import React, { useState, useEffect, useCallback } from 'react';
import './Dashboard.css';

export default function Dashboard() {
    const [weather, setWeather] = useState(null);
    const [marketPrices, setMarketPrices] = useState([]);
    const [searchQuery, setSearchQuery] = useState('');
    const [loadingPrices, setLoadingPrices] = useState(true);

    // Soil state
    const [soilData, setSoilData] = useState(null);
    const [soilLoading, setSoilLoading] = useState(true);
    const [soilError, setSoilError] = useState(false);
    const [locationSource, setLocationSource] = useState(''); // 'gps' | 'ip' | 'city'
    const [needsCityInput, setNeedsCityInput] = useState(false);
    const [cityInput, setCityInput] = useState('');
    const [manualSoil, setManualSoil] = useState('');   // '' = use auto-detected
    const [userCoords, setUserCoords] = useState(null);

    // ── Soil type static data (for manual override) ──────────────────────
    const staticSoilData = {
        Loamy: {
            displayName: 'Loamy', soilType: 'Loamy',
            desc: 'Excellent drainage and nutrient retention. The most fertile and versatile soil.',
            crops: ['Wheat', 'Sugarcane', 'Cotton', 'Vegetables'],
            ph: '6.0 – 7.0', irrigation: 'Moderate (every 4–5 days)',
            fertilizer: 'Balanced NPK (10-10-10)', waterRetention: 80,
            aiSuggestions: [
                'Apply balanced NPK fertilizer at sowing time for optimal growth.',
                'Maintain consistent moisture — check every 4 days.',
                'Rotate crops each season to preserve soil nutrients.',
            ],
        },
        Clay: {
            displayName: 'Clay', soilType: 'Clay',
            desc: 'High water retention but poor drainage. Can become waterlogged easily.',
            crops: ['Rice', 'Cabbage', 'Jute', 'Sugarcane'],
            ph: '6.5 – 7.5', irrigation: 'Light (every 7–9 days)',
            fertilizer: 'High Phosphorus (P-rich)', waterRetention: 95,
            aiSuggestions: [
                'Avoid over-irrigation — clay retains water for up to 9 days.',
                'Add gypsum to improve drainage and aeration.',
                'Rice and jute thrive best in this soil type.',
            ],
        },
        Sandy: {
            displayName: 'Sandy', soilType: 'Sandy',
            desc: 'Drains quickly with low nutrient retention. Needs frequent watering.',
            crops: ['Groundnut', 'Carrot', 'Potato', 'Melon'],
            ph: '5.5 – 6.5', irrigation: 'Frequent (every 2–3 days)',
            fertilizer: 'Organic compost + Nitrogen-rich', waterRetention: 30,
            aiSuggestions: [
                'Use drip irrigation to minimise water loss in sandy soil.',
                'Apply heavy organic compost to improve nutrient retention.',
                'Groundnut and potato grow exceptionally well in sandy soil.',
            ],
        },
        Black: {
            displayName: 'Black (Regur)', soilType: 'Black',
            desc: 'Rich in minerals and high moisture retention. Cracks in dry weather.',
            crops: ['Cotton', 'Soybean', 'Sunflower', 'Sorghum'],
            ph: '7.5 – 8.5', irrigation: 'Low (every 8–12 days)',
            fertilizer: 'Potassium-rich + Lime', waterRetention: 90,
            aiSuggestions: [
                'Sow cotton after the first heavy rain to maximise yield.',
                'Add lime to neutralise high pH and improve nutrient uptake.',
                'Deep ploughing before kharif season improves moisture storage.',
            ],
        },
        Silt: {
            displayName: 'Silt', soilType: 'Silt',
            desc: 'Fertile and soft. Retains moisture well but compacts under heavy rain.',
            crops: ['Wheat', 'Maize', 'Grasses', 'Oilseeds'],
            ph: '6.0 – 7.0', irrigation: 'Moderate (every 5–6 days)',
            fertilizer: 'Organic matter + NPK', waterRetention: 70,
            aiSuggestions: [
                'Plant cover crops in off-season to prevent erosion.',
                'Avoid heavy machinery on wet silt to prevent soil compaction.',
                'Wheat and maize yield best in well-prepared silt beds.',
            ],
        },
    };

    // ── Fetch weather ──────────────────────────────────────────────────────
    useEffect(() => {
        const fetchWeather = (lat, lon) => {
            fetch(`http://127.0.0.1:8000/api/weather?lat=${lat}&lon=${lon}`)
                .then(r => r.json())
                .then(d => setWeather(d))
                .catch(e => console.error(e));
        };

        if ('geolocation' in navigator) {
            navigator.geolocation.getCurrentPosition(
                pos => fetchWeather(pos.coords.latitude, pos.coords.longitude),
                () => fetchWeather(28.6139, 77.2090)
            );
        } else {
            fetchWeather(28.6139, 77.2090);
        }
    }, []);

    // ── Core: fetch soil by lat/lon ────────────────────────────────────────
    const fetchSoilByCoords = useCallback((lat, lon, source) => {
        setUserCoords({ lat, lon });
        setLocationSource(source);
        setSoilLoading(true);
        setSoilError(false);
        setNeedsCityInput(false);
        fetch(`http://127.0.0.1:8000/api/soil?lat=${lat}&lon=${lon}`)
            .then(r => r.json())
            .then(d => { setSoilData(d); setSoilLoading(false); })
            .catch(() => { setSoilError(true); setSoilLoading(false); });
    }, []);

    // ── Fetch soil by city name (via Nominatim search) ─────────────────────
    const fetchSoilByCity = useCallback((city) => {
        setSoilLoading(true);
        setSoilError(false);
        const url = `https://nominatim.openstreetmap.org/search?q=${encodeURIComponent(city)},India&format=json&limit=1`;
        fetch(url, { headers: { 'User-Agent': 'SmartCropAdvisory/1.0' } })
            .then(r => r.json())
            .then(results => {
                if (results && results.length > 0) {
                    const { lat, lon } = results[0];
                    fetchSoilByCoords(parseFloat(lat), parseFloat(lon), 'city');
                } else {
                    setSoilError(true);
                    setSoilLoading(false);
                }
            })
            .catch(() => { setSoilError(true); setSoilLoading(false); });
    }, [fetchSoilByCoords]);

    // ── IP-based geolocation fallback ──────────────────────────────────────
    const tryIPGeolocation = useCallback(() => {
        fetch('https://ipapi.co/json/')
            .then(r => r.json())
            .then(d => {
                if (d.latitude && d.longitude) {
                    fetchSoilByCoords(d.latitude, d.longitude, 'ip');
                } else {
                    setNeedsCityInput(true);
                    setSoilLoading(false);
                }
            })
            .catch(() => { setNeedsCityInput(true); setSoilLoading(false); });
    }, [fetchSoilByCoords]);

    // ── Auto-detect: GPS → IP → city input ────────────────────────────────
    useEffect(() => {
        if ('geolocation' in navigator) {
            navigator.geolocation.getCurrentPosition(
                pos => fetchSoilByCoords(pos.coords.latitude, pos.coords.longitude, 'gps'),
                () => {
                    console.warn('GPS denied — trying IP geolocation');
                    tryIPGeolocation();
                },
                { timeout: 8000 }
            );
        } else {
            tryIPGeolocation();
        }
    }, [fetchSoilByCoords, tryIPGeolocation]);

    const handleCitySubmit = (e) => {
        e.preventDefault();
        if (cityInput.trim()) fetchSoilByCity(cityInput.trim());
    };

    // ── Re-fetch soil when manual override changes ─────────────────────────
    const handleManualSoilChange = (e) => {
        setManualSoil(e.target.value);
    };

    const handleAutoDetect = () => {
        setManualSoil('');
        setCityInput('');
        if ('geolocation' in navigator) {
            setSoilLoading(true);
            navigator.geolocation.getCurrentPosition(
                pos => fetchSoilByCoords(pos.coords.latitude, pos.coords.longitude, 'gps'),
                () => tryIPGeolocation(),
                { timeout: 8000 }
            );
        } else {
            tryIPGeolocation();
        }
    };

    // Decide which soil info to show
    const activeSoil = manualSoil
        ? staticSoilData[manualSoil]
        : soilData;

    // ── Market prices ──────────────────────────────────────────────────────
    useEffect(() => {
        const handler = setTimeout(() => {
            setLoadingPrices(true);
            const url = searchQuery
                ? `http://127.0.0.1:8000/api/prices?q=${searchQuery}`
                : `http://127.0.0.1:8000/api/prices`;
            fetch(url)
                .then(r => r.json())
                .then(d => { setMarketPrices(d.prices || []); setLoadingPrices(false); })
                .catch(() => setLoadingPrices(false));
        }, 500);
        return () => clearTimeout(handler);
    }, [searchQuery]);

    return (
        <div className="dashboard animate-enter">
            <h2 className="greeting">Hello, Farmer 🧑‍🌾</h2>
            <p className="subtitle">Here is your farm overview for today.</p>

            <div className="widgets-grid">

                {/* ── Weather Widget ────────────────────────────────────── */}
                <div className="widget weather-widget glass delay-100">
                    <h3>🌤️ Weather</h3>
                    {weather ? (
                        <div className="weather-data">
                            <div className="temp">{weather.temperature}°C</div>
                            <div className="metrics-grid">
                                <div className="metric-item">
                                    <span className="metric-icon">💧</span>
                                    <span className="metric-label">Humidity</span>
                                    <span className="metric-value">{weather.humidity}%</span>
                                </div>
                                <div className="metric-item">
                                    <span className="metric-icon">🌧️</span>
                                    <span className="metric-label">Rain</span>
                                    <span className="metric-value">{weather.precipitation ?? 0} mm</span>
                                </div>
                                <div className="metric-item">
                                    <span className="metric-icon">💨</span>
                                    <span className="metric-label">Wind</span>
                                    <span className="metric-value">{weather.wind_speed ?? 0} km/h</span>
                                </div>
                            </div>
                            {weather.alert && <div className="alert-badge">⚠️ {weather.alert}</div>}
                            {weather.suggestions?.length > 0 && (
                                <div style={{ marginTop: '0.75rem' }}>
                                    {weather.suggestions.map((s, i) => (
                                        <div key={i} className="alert-badge" style={{ marginTop: '0.5rem' }}>💡 {s}</div>
                                    ))}
                                </div>
                            )}
                        </div>
                    ) : (
                        <p style={{ color: 'var(--text-muted)' }}>Loading weather...</p>
                    )}
                </div>

                {/* ── Market Prices Widget ──────────────────────────────── */}
                <div className="widget prices-widget glass delay-200">
                    <h3>📈 Live Mandi Prices</h3>
                    <input
                        type="text"
                        placeholder="Search crops... (e.g. Tomato)"
                        value={searchQuery}
                        onChange={e => setSearchQuery(e.target.value)}
                        className="search-input"
                    />
                    {loadingPrices ? (
                        <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>Searching markets...</p>
                    ) : (
                        <div style={{ maxHeight: '220px', overflowY: 'auto' }}>
                            <ul>
                                {marketPrices.length > 0 ? marketPrices.map((item, idx) => (
                                    <li key={idx}>
                                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                                            <strong>{item.commodity}</strong>
                                            <span>₹{item.modal_price} /q</span>
                                        </div>
                                        <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginTop: '2px' }}>
                                            {item.market}{item.state ? `, ${item.state}` : ''} • {item.arrival_date || 'Today'}
                                        </div>
                                    </li>
                                )) : (
                                    <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>No records found. Try searching by crop name.</p>
                                )}
                            </ul>
                        </div>
                    )}
                </div>

                {/* ── Soil Profile Widget ───────────────────────────────── */}
                <div className="widget soil-widget glass delay-300">
                    <div className="soil-header">
                        <h3>🌱 Soil Profile</h3>
                        {!manualSoil && soilData?.locationLabel && (
                            <span className="location-badge">
                                {locationSource === 'gps' ? '📡' : locationSource === 'ip' ? '🌐' : '🔍'}{' '}
                                {soilData.locationLabel}
                            </span>
                        )}
                    </div>

                    {/* Override controls */}
                    <div className="soil-controls">
                        <select
                            value={manualSoil}
                            onChange={handleManualSoilChange}
                            className="soil-select"
                        >
                            <option value="">🛰️ Auto-detect from location</option>
                            <option value="Loamy">Loamy Soil</option>
                            <option value="Clay">Clay Soil</option>
                            <option value="Sandy">Sandy Soil</option>
                            <option value="Black">Black Soil</option>
                            <option value="Silt">Silt Soil</option>
                        </select>
                        {manualSoil && (
                            <button className="auto-detect-btn" onClick={handleAutoDetect}>
                                🛰️ Use My Location
                            </button>
                        )}
                    </div>

                    {/* Loading shimmer */}
                    {!manualSoil && soilLoading && (
                        <div className="soil-shimmer">
                            <div className="shimmer-line" style={{ width: '60%' }} />
                            <div className="shimmer-line" style={{ width: '90%' }} />
                            <div className="shimmer-line" style={{ width: '75%' }} />
                            <p style={{ fontSize: '0.78rem', color: 'var(--text-muted)', marginTop: '0.4rem' }}>Detecting your location...</p>
                        </div>
                    )}

                    {/* City input — when both GPS and IP fail */}
                    {!manualSoil && needsCityInput && !soilLoading && (
                        <div className="city-input-wrapper">
                            <p className="city-input-label">📍 Could not auto-detect your location. Enter your city:</p>
                            <form onSubmit={handleCitySubmit} className="city-form">
                                <input
                                    type="text"
                                    value={cityInput}
                                    onChange={e => setCityInput(e.target.value)}
                                    placeholder="e.g. Hyderabad, Pune, Jaipur"
                                    className="search-input"
                                    autoFocus
                                />
                                <button type="submit" className="auto-detect-btn" style={{ marginTop: '0.5rem', width: '100%' }}>
                                    🔍 Find Soil for My City
                                </button>
                            </form>
                        </div>
                    )}

                    {/* Error fallback */}
                    {!manualSoil && soilError && !soilLoading && !needsCityInput && (
                        <div className="soil-error">
                            ⚠️ Could not detect soil. Try selecting a soil type manually, or enter your city above.
                        </div>
                    )}

                    {/* Soil details */}
                    {activeSoil && (
                        <div className="soil-body">
                            <div className="soil-type-badge">
                                {activeSoil.displayName}
                                {!manualSoil && <span className="auto-tag">auto-detected</span>}
                            </div>

                            <p className="soil-desc">{activeSoil.desc}</p>

                            <div className="soil-stat-grid">
                                <div className="soil-stat">
                                    <span className="soil-stat-label">🧪 pH Range</span>
                                    <span className="soil-stat-value">{activeSoil.ph}</span>
                                </div>
                                <div className="soil-stat">
                                    <span className="soil-stat-label">💧 Irrigation</span>
                                    <span className="soil-stat-value">{activeSoil.irrigation}</span>
                                </div>
                                <div className="soil-stat">
                                    <span className="soil-stat-label">🌿 Fertilizer</span>
                                    <span className="soil-stat-value">{activeSoil.fertilizer}</span>
                                </div>
                            </div>

                            <div className="soil-moisture-bar">
                                <div className="soil-moisture-label">
                                    <span>💦 Water Retention</span>
                                    <span>{activeSoil.waterRetention}%</span>
                                </div>
                                <div className="moisture-track">
                                    <div className="moisture-fill" style={{ width: `${activeSoil.waterRetention}%` }} />
                                </div>
                            </div>

                            {/* Best crops */}
                            <div className="soil-crops">
                                <p className="soil-stat-label" style={{ marginBottom: '0.5rem' }}>🌾 Best Crops</p>
                                <div className="crop-tags">
                                    {activeSoil.crops.map((crop, i) => (
                                        <span key={i} className="crop-tag">{crop}</span>
                                    ))}
                                </div>
                            </div>

                            {/* AI Suggestions */}
                            {activeSoil.aiSuggestions?.length > 0 && (
                                <div className="ai-suggestions">
                                    <p className="soil-stat-label" style={{ marginBottom: '0.6rem' }}>
                                        🤖 AI Suggestions {!manualSoil && soilData?.locationLabel && `for ${soilData.locationLabel}`}
                                    </p>
                                    <div className="suggestion-list">
                                        {activeSoil.aiSuggestions.map((tip, i) => (
                                            <div key={i} className="suggestion-item">
                                                <span className="suggestion-num">{i + 1}</span>
                                                <span>{tip}</span>
                                            </div>
                                        ))}
                                    </div>
                                </div>
                            )}
                        </div>
                    )}
                </div>

            </div>
        </div>
    );
}
