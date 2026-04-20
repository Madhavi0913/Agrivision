import { useState, useEffect } from 'react';
import { History, Activity, TrendingUp } from 'lucide-react';
import axios from 'axios';

const HistoryTracker = () => {
  const [data, setData] = useState({ disease_history: [], yield_history: [] });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchHistory = async () => {
      try {
        const userId = localStorage.getItem('userId');
        const response = await axios.get(`http://${window.location.hostname}:8000/api/history/?user_id=${userId || ''}`);
        setData(response.data);
      } catch (error) {
        console.error("Failed to load history", error);
      } finally {
        setLoading(false);
      }
    };
    fetchHistory();
  }, []);

  // Dynamic Retranslation Hook
  useEffect(() => {
    if (!loading && (data.disease_history.length > 0 || data.yield_history.length > 0)) {
      setTimeout(() => {
        const select = document.querySelector('.goog-te-combo');
        if (select && select.value && select.value !== 'en') {
          select.dispatchEvent(new Event('change', { bubbles: true }));
        }
      }, 100);
    }
  }, [loading, data]);

  if (loading) {
    return <div style={{ padding: '4rem', textAlign: 'center' }}>Loading historical data...</div>;
  }

  return (
    <div className="animate-fade-in" style={{ padding: '2rem 0' }}>
      <h1 style={{ fontSize: '2.5rem', marginBottom: '2rem', display: 'flex', alignItems: 'center', gap: '0.75rem', color: 'var(--color-primary-dark)' }}>
        <History size={36} color="var(--color-primary)" />
        Activity History
      </h1>

      <div style={{ display: 'grid', gridTemplateColumns: 'minmax(0, 1fr) minmax(0, 1fr)', gap: '2rem' }}>
        
        {/* Disease History */}
        <div>
          <h2 style={{ fontSize: '1.5rem', marginBottom: '1.5rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Activity size={24} /> Pathologies Scanned
          </h2>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            {data.disease_history.map(item => (
              <div key={item.id} className="card glass" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <div>
                  <div style={{ fontSize: '1.1rem', fontWeight: 600 }}>{item.disease}</div>
                  <div style={{ fontSize: '0.85rem', color: 'var(--color-text-light)' }}>
                    {new Date(item.date).toLocaleDateString()} at {new Date(item.date).toLocaleTimeString()}
                  </div>
                </div>
                <div style={{ 
                  padding: '0.25rem 0.75rem', 
                  borderRadius: '20px', 
                  fontSize: '0.85rem', 
                  fontWeight: 600,
                  backgroundColor: item.severity === 'High' ? '#ffebee' : '#e8f5e9',
                  color: item.severity === 'High' ? '#c62828' : '#2e7d32' 
                }}>
                  {item.severity}
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Yield History */}
        <div>
          <h2 style={{ fontSize: '1.5rem', marginBottom: '1.5rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <TrendingUp size={24} /> Yield Projections
          </h2>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            {data.yield_history.map(item => (
              <div key={item.id} className="card glass" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <div>
                  <div style={{ fontSize: '1.1rem', fontWeight: 600 }}>{item.crop}</div>
                  <div style={{ fontSize: '0.85rem', color: 'var(--color-text-light)' }}>
                     {new Date(item.date).toLocaleDateString()} at {new Date(item.date).toLocaleTimeString()}
                  </div>
                </div>
                <div style={{ fontSize: '1.25rem', fontWeight: 800, color: 'var(--color-primary-dark)' }}>
                  {item.predicted_yield} t
                </div>
              </div>
            ))}
          </div>
        </div>

      </div>
    </div>
  );
};

export default HistoryTracker;
