import { useState, useEffect } from 'react';
import { Calculator, Sprout, TrendingUp, MapPin, IndianRupee, Landmark, CheckCircle } from 'lucide-react';
import axios from 'axios';
import { MapContainer, TileLayer, Marker, useMapEvents } from 'react-leaflet';

const MapClickHandler = ({ setCoords }) => {
  useMapEvents({
    click(e) {
      setCoords(e.latlng);
    },
  });
  return null;
};

const YieldPredictor = ({ user }) => {
  const [formData, setFormData] = useState({
    crop_type: 'Wheat',
    season: 'Kharif',
    temperature: 25.0,
    rainfall: 120.0,
    area: 5.0
  });

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const [coords, setCoords] = useState(null);
  const [location, setLocation] = useState('');
  const [inputType, setInputType] = useState('text');
  const [weatherLoading, setWeatherLoading] = useState(false);
  const [weatherError, setWeatherError] = useState('');

  // Market Price State
  const [marketPrices, setMarketPrices] = useState(null);
  const [selectedMarketCrop, setSelectedMarketCrop] = useState('Wheat');

  useEffect(() => {
    const fetchMarketPrices = async () => {
      try {
        const res = await axios.get(`http://${window.location.hostname}:8000/api/yield/market-prices`);
        setMarketPrices(res.data);
      } catch (err) {
        console.error("Failed to fetch market prices", err);
      }
    };
    fetchMarketPrices();
  }, []);

  useEffect(() => {
    if (result) {
      setTimeout(() => {
        const select = document.querySelector('.goog-te-combo');
        if (select && select.value && select.value !== 'en') {
          select.dispatchEvent(new Event('change', { bubbles: true }));
        }
      }, 100);
    }
  }, [result]);

  const handleFetchWeather = async () => {
    if (inputType === 'text' && !location.trim()) return;
    if (inputType === 'map' && !coords) return;
    
    setWeatherLoading(true);
    setWeatherError('');
    try {
      let url = `http://${window.location.hostname}:8000/api/yield/weather?season=${formData.season}`;
      if (inputType === 'text') {
        url += `&location=${encodeURIComponent(location)}`;
      } else {
        url += `&lat=${coords.lat}&lon=${coords.lng}`;
      }
      
      const response = await axios.get(url);
      if (response.data.error) {
        setWeatherError(response.data.error);
      } else {
        setFormData(prev => ({
          ...prev,
          temperature: response.data.temperature,
          rainfall: response.data.rainfall
        }));
        setWeatherError('Successfully synchronized weather data for this location!');
      }
    } catch (err) {
      setWeatherError('Failed to fetch weather data.');
    } finally {
      setWeatherLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const payload = { ...formData, user_id: user?.id };
      const response = await axios.post(`http://${window.location.hostname}:8000/api/yield/`, payload);
      setResult(response.data);
    } catch (error) {
      console.error("Predict error", error);
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: isNaN(value) ? value : parseFloat(value) }));
  };

  return (
    <div className="animate-fade-in" style={{ padding: '2rem 0', width: '100%' }}>
      <header style={{ textAlign: 'center', marginBottom: '3rem' }}>
        <h1 style={{ display: 'inline-flex', alignItems: 'center', gap: '0.75rem', fontSize: '2.5rem', color: 'var(--color-primary-dark)' }}>
          <Calculator size={36} color="var(--color-primary)" />
          Enterprise Yield & Financial Predictor
        </h1>
        <p style={{ color: 'var(--color-text-light)', marginTop: '0.5rem', maxWidth: '700px', margin: '0.5rem auto' }}>
          Drop a pin on your precise farm location. The system will pull localized historic weather and compute both physical output and expected financial revenue.
        </p>
      </header>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(400px, 1fr))', gap: '2rem', marginBottom: '3rem' }}>
        
        <div className="card glass">
          <form onSubmit={handleSubmit}>
            <div className="form-group" style={{ background: 'rgba(0,0,0,0.03)', padding: '1rem', borderRadius: '8px', marginBottom: '1.5rem', border: '1px solid var(--color-border)' }}>
              <div style={{ display: 'flex', gap: '1rem', marginBottom: '1rem', borderBottom: '1px solid var(--color-border)', paddingBottom: '0.5rem' }}>
                <button 
                  type="button" 
                  onClick={() => setInputType('text')}
                  style={{ background: 'none', border: 'none', color: inputType === 'text' ? 'var(--color-primary-dark)' : 'var(--color-text-light)', fontWeight: inputType === 'text' ? 700 : 500, cursor: 'pointer', fontSize: '1rem' }}
                >
                  Text Search
                </button>
                <button 
                  type="button" 
                  onClick={() => setInputType('map')}
                  style={{ background: 'none', border: 'none', color: inputType === 'map' ? 'var(--color-primary-dark)' : 'var(--color-text-light)', fontWeight: inputType === 'map' ? 700 : 500, cursor: 'pointer', fontSize: '1rem', display: 'flex', alignItems: 'center', gap: '0.25rem' }}
                >
                  <MapPin size={16} /> Interactive Map
                </button>
              </div>
              
              {inputType === 'map' ? (
                <div style={{ height: '200px', width: '100%', borderRadius: '8px', overflow: 'hidden', marginBottom: '1rem', border: '1px solid #ccc' }}>
                  <MapContainer center={[20.5937, 78.9629]} zoom={4} style={{ height: '100%', width: '100%' }}>
                    <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
                    <MapClickHandler setCoords={setCoords} />
                    {coords && <Marker position={coords} />}
                  </MapContainer>
                </div>
              ) : (
                <div style={{ marginBottom: '1rem' }}>
                  <input 
                    type="text" 
                    className="form-control" 
                    placeholder="Enter City or Region Name (e.g. Pune)" 
                    value={location}
                    onChange={(e) => setLocation(e.target.value)}
                  />
                </div>
              )}

              <button 
                type="button" 
                onClick={handleFetchWeather}
                disabled={weatherLoading || (inputType === 'map' ? !coords : !location)}
                className="btn btn-primary"
                style={{ width: '100%' }}
              >
                {weatherLoading ? 'Synchronizing Satellites...' : 'Pull Climate Data'}
              </button>
              
              {weatherError && <div style={{ fontSize: '0.85rem', color: weatherError.includes('Success') ? 'green' : 'red', marginTop: '0.75rem', fontWeight: 600, textAlign: 'center' }}>{weatherError}</div>}
            </div>

            <div style={{ display: 'flex', gap: '1rem' }}>
              <div className="form-group" style={{ flex: 1 }}>
                <label className="form-label">Crop Type</label>
                <select className="form-control" name="crop_type" value={formData.crop_type} onChange={handleChange}>
                  <option value="Wheat">Wheat</option>
                  <option value="Rice">Rice</option>
                  <option value="Maize">Maize</option>
                  <option value="Tomato">Tomato</option>
                  <option value="Potato">Potato</option>
                </select>
              </div>
              <div className="form-group" style={{ flex: 1 }}>
                <label className="form-label">Season</label>
                <select className="form-control" name="season" value={formData.season} onChange={handleChange}>
                  <option value="Kharif">Kharif</option>
                  <option value="Rabi">Rabi</option>
                  <option value="Zaid">Zaid</option>
                </select>
              </div>
            </div>

            <div style={{ display: 'flex', gap: '1rem' }}>
              <div className="form-group" style={{ flex: 1 }}>
                <label className="form-label">Avg Temp (°C)</label>
                <input type="number" step="0.1" className="form-control" name="temperature" value={formData.temperature} onChange={handleChange} />
              </div>
              <div className="form-group" style={{ flex: 1 }}>
                <label className="form-label">Rainfall (mm)</label>
                <input type="number" step="0.1" className="form-control" name="rainfall" value={formData.rainfall} onChange={handleChange} />
              </div>
            </div>

            <div className="form-group">
              <label className="form-label">Farm Area (Hectares)</label>
              <input type="number" step="0.1" className="form-control" name="area" value={formData.area} onChange={handleChange} />
            </div>

            <button type="submit" className="btn btn-primary" style={{ width: '100%', marginTop: '0.5rem' }} disabled={loading}>
              {loading ? 'Crunching Numbers...' : 'Compute Enterprise Forecast'}
            </button>
          </form>
        </div>

        {/* Results Pane */}
        <div>
          {result ? (
            <div className="card animate-fade-in" style={{ background: 'linear-gradient(135deg, #1b5e20 0%, #003300 100%)', color: 'white', border: 'none', height: '100%', display: 'flex', flexDirection: 'column', justifyContent: 'flex-start' }}>
              
              <div style={{ textAlign: 'center', marginBottom: '2rem' }}>
                <TrendingUp size={40} color="rgba(255,255,255,0.8)" style={{ margin: '0 auto 1rem' }} />
                <h3 style={{ textTransform: 'uppercase', letterSpacing: '2px', fontSize: '0.85rem', color: 'rgba(255,255,255,0.7)', marginBottom: '0.5rem' }}>
                  Total Physical Yield
                </h3>
                <div style={{ fontSize: '3.5rem', fontWeight: 800, lineHeight: 1 }}>
                  {result.predicted_yield_tons}
                  <span style={{ fontSize: '1.25rem', fontWeight: 400, marginLeft: '0.5rem' }}>Tons</span>
                </div>
              </div>

              <div style={{ textAlign: 'center', backgroundColor: 'rgba(255,255,255,0.1)', padding: '1.5rem', borderRadius: '12px', marginBottom: '2rem' }}>
                <h3 style={{ textTransform: 'uppercase', letterSpacing: '1px', fontSize: '0.85rem', color: '#fbc02d', marginBottom: '0.5rem', display: 'flex', alignItems:'center', justifyContent:'center', gap:'0.5rem' }}>
                  <IndianRupee size={16} /> Estimated Market Revenue
                </h3>
                <div style={{ fontSize: '2.5rem', fontWeight: 800, color: '#fbc02d', lineHeight: 1 }}>
                  ₹{result.estimated_revenue_inr.toLocaleString('en-IN')}
                </div>
              </div>
              
              <div style={{ display: 'flex', justifyContent: 'space-around', borderTop: '1px solid rgba(255,255,255,0.2)', paddingTop: '1.5rem', marginBottom: '2rem' }}>
                <div style={{ textAlign: 'center' }}>
                  <div style={{ fontSize: '0.8rem', color: 'rgba(255,255,255,0.7)' }}>Per Hectare</div>
                  <div style={{ fontSize: '1.2rem', fontWeight: 600 }}>{result.yield_per_hectare} t/ha</div>
                </div>
                <div style={{ textAlign: 'center' }}>
                  <div style={{ fontSize: '0.8rem', color: 'rgba(255,255,255,0.7)' }}>AI Confidence</div>
                  <div style={{ fontSize: '1.2rem', fontWeight: 600 }}>{result.confidence_interval}</div>
                </div>
              </div>

              {/* Yield Recommendations */}
              {result.recommendations && result.recommendations.length > 0 && (
                <div style={{ backgroundColor: 'rgba(0,0,0,0.2)', padding: '1.5rem', borderRadius: '12px' }}>
                  <h4 style={{ color: '#81c784', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                    <CheckCircle size={18} /> Optimization Recommendations
                  </h4>
                  <ul style={{ margin: 0, paddingLeft: '1.5rem', color: 'rgba(255,255,255,0.9)', fontSize: '0.9rem', lineHeight: 1.5 }}>
                    {result.recommendations.map((rec, i) => (
                      <li key={i} style={{ marginBottom: '0.5rem' }}>{rec}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          ) : (
            <div className="card glass" style={{ height: '100%', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', backgroundColor: 'rgba(0,0,0,0.02)', borderStyle: 'dashed' }}>
              <Sprout size={64} color="var(--color-border)" style={{ marginBottom: '1rem' }} />
              <p style={{ color: 'var(--color-text-light)', textAlign: 'center', maxWidth: '250px' }}>Pinpoint your farm and generate your Enterprise Forecast.</p>
            </div>
          )}
        </div>
      </div>

      {/* Live Market Value Module */}
      <div className="card glass animate-fade-in" style={{ padding: '2rem', borderTop: '4px solid #fbc02d' }}>
        <h2 style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1.5rem', color: 'var(--color-primary-dark)' }}>
          <Landmark size={28} color="#fbc02d" />
          Live Daily Market Values (2024 MSP)
        </h2>
        <div style={{ display: 'flex', gap: '2rem', alignItems: 'flex-start', flexWrap: 'wrap' }}>
          <div style={{ flex: '1', minWidth: '250px' }}>
            <label className="form-label">Select Crop to view real-time market value</label>
            <select 
              className="form-control" 
              value={selectedMarketCrop} 
              onChange={(e) => setSelectedMarketCrop(e.target.value)}
              style={{ fontSize: '1.1rem', padding: '0.75rem' }}
            >
              <option value="Wheat">Wheat</option>
              <option value="Rice">Rice</option>
              <option value="Maize">Maize</option>
              <option value="Tomato">Tomato</option>
              <option value="Potato">Potato</option>
            </select>
            <p style={{ fontSize: '0.85rem', color: 'var(--color-text-light)', marginTop: '0.5rem' }}>
              Values represent the Indian Government Minimum Support Prices per Metric Ton.
            </p>
          </div>
          
          <div style={{ flex: '2', minWidth: '250px', backgroundColor: 'rgba(251, 192, 45, 0.1)', padding: '2rem', borderRadius: '12px', textAlign: 'center', border: '1px dashed #fbc02d' }}>
            <h3 style={{ textTransform: 'uppercase', letterSpacing: '1px', fontSize: '0.9rem', color: '#856404', marginBottom: '0.5rem' }}>
              Current Value per Ton
            </h3>
            {marketPrices ? (
              <div style={{ fontSize: '3.5rem', fontWeight: 800, color: '#f57f17', lineHeight: 1 }}>
                ₹{marketPrices[selectedMarketCrop]?.toLocaleString('en-IN') || '15,000'}
              </div>
            ) : (
              <div style={{ fontSize: '2rem', color: '#f57f17' }}>Loading terminal...</div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default YieldPredictor;
