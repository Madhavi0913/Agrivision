import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Scan, Sprout, ShieldAlert, ArrowRight, BarChart2, Activity, Target, AlertTriangle } from 'lucide-react';
import axios from 'axios';
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const COLORS = ['#2e7d32', '#fbc02d', '#d32f2f', '#1976d2', '#7b1fa2', '#c2185b'];

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [alertData, setAlertData] = useState(null);

  useEffect(() => {
    const fetchAnalytics = async () => {
      try {
        const response = await axios.get(`http://${window.location.hostname}:8000/api/history/analytics`);
        setStats(response.data);
        
        const alertObj = await axios.get(`http://${window.location.hostname}:8000/api/history/alerts`);
        if (alertObj.data.alert) {
          setAlertData(alertObj.data);
        }
      } catch (error) {
        console.error("Failed to load analytics or alerts", error);
      }
    };
    fetchAnalytics();
  }, []);
  return (
    <div className="animate-fade-in" style={{ padding: '2rem 0' }}>
      <header style={{ marginBottom: '3rem', textAlign: 'center' }}>
        <h1 style={{ fontSize: '3rem', color: 'var(--color-primary-dark)', marginBottom: '1rem' }}>
          Smart Agriculture at Your Fingertips
        </h1>
        <p style={{ fontSize: '1.25rem', color: 'var(--color-text-light)', maxWidth: '600px', margin: '0 auto' }}>
          Leverage State-of-the-art AI to instantly detect crop diseases and accurately forecast your harvest yield.
        </p>
      </header>

      {alertData && (
        <div className="card animate-fade-in" style={{ backgroundColor: '#ffebee', border: '1px solid #ffcdd2', borderLeft: '6px solid #d32f2f', marginBottom: '2rem', display: 'flex', alignItems: 'center', gap: '1rem', padding: '1.5rem', margin: '0 auto 2rem auto', maxWidth: '800px' }}>
          <AlertTriangle size={48} color="#d32f2f" style={{ animation: 'pulse 2s infinite' }} />
          <div>
            <h3 style={{ color: '#c62828', marginBottom: '0.25rem', fontSize: '1.25rem', textTransform: 'uppercase', letterSpacing: '1px' }}>System Alert: Biological Threat Detected</h3>
            <p style={{ color: '#b71c1c', fontWeight: 600 }}>{alertData.message}</p>
          </div>
        </div>
      )}

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '2rem' }}>
        
        {/* Tool 1 */}
        <div className="card glass" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center' }}>
          <div style={{ backgroundColor: '#e8f5e9', padding: '1.5rem', borderRadius: '50%', marginBottom: '1.5rem' }}>
            <Scan size={48} color="var(--color-primary)" />
          </div>
          <h2 style={{ marginBottom: '1rem', fontSize: '1.5rem' }}>Disease Scanner</h2>
          <p style={{ color: 'var(--color-text-light)', marginBottom: '2rem', flex: 1 }}>
            Upload an image of a leaf. Our MobileNet core instantly identifies the pathogen and provides organic treatment plans.
          </p>
          <Link to="/disease" className="btn btn-primary" style={{ width: '100%', textDecoration: 'none' }}>
            Open Scanner <ArrowRight size={16} />
          </Link>
        </div>

        {/* Tool 2 */}
        <div className="card glass" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center' }}>
          <div style={{ backgroundColor: '#fff8e1', padding: '1.5rem', borderRadius: '50%', marginBottom: '1.5rem' }}>
            <Sprout size={48} color="var(--color-accent)" />
          </div>
          <h2 style={{ marginBottom: '1rem', fontSize: '1.5rem' }}>Yield Predictor</h2>
          <p style={{ color: 'var(--color-text-light)', marginBottom: '2rem', flex: 1 }}>
            Input your environmental and soil parameters to receive an accurate Random Forest forecast of your seasonal yield.
          </p>
          <Link to="/yield" className="btn btn-outline" style={{ width: '100%', textDecoration: 'none' }}>
            Start Prediction <ArrowRight size={16} />
          </Link>
        </div>

      </div>

      {/* Analytics Panel */}
      {stats && (
        <div className="card glass animate-fade-in" style={{ marginTop: '3rem', padding: '2rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '2rem', borderBottom: '1px solid var(--color-border)', paddingBottom: '1rem' }}>
            <BarChart2 size={32} color="var(--color-primary-dark)" />
            <h2 style={{ fontSize: '1.8rem', color: 'var(--color-primary-dark)' }}>Platform Analytics</h2>
          </div>
          
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '2rem' }}>
            <div style={{ textAlign: 'center', padding: '1.5rem', backgroundColor: 'rgba(46, 125, 50, 0.05)', borderRadius: '12px' }}>
              <Activity size={36} color="var(--color-primary)" style={{ margin: '0 auto 1rem' }} />
              <div style={{ fontSize: '2.5rem', fontWeight: 800, color: 'var(--color-primary)' }}>{stats.total_disease_scans}</div>
              <div style={{ color: 'var(--color-text-light)', fontWeight: 600 }}>Total Disease Scans</div>
            </div>

            <div style={{ textAlign: 'center', padding: '1.5rem', backgroundColor: 'rgba(255, 143, 0, 0.05)', borderRadius: '12px' }}>
              <Target size={36} color="var(--color-accent)" style={{ margin: '0 auto 1rem' }} />
              <div style={{ fontSize: '2.5rem', fontWeight: 800, color: 'var(--color-accent)' }}>{stats.total_yield_predictions}</div>
              <div style={{ color: 'var(--color-text-light)', fontWeight: 600 }}>Yield Predictions Run</div>
            </div>

            <div style={{ textAlign: 'center', padding: '1.5rem', backgroundColor: 'rgba(211, 47, 47, 0.05)', borderRadius: '12px' }}>
              <ShieldAlert size={36} color="#d32f2f" style={{ margin: '0 auto 1rem' }} />
              <div style={{ fontSize: '1.5rem', fontWeight: 700, color: '#d32f2f', minHeight: '3.5rem', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                {stats.most_frequent_disease.split('_').join(' ')}
              </div>
              <div style={{ color: 'var(--color-text-light)', fontWeight: 600 }}>Most Common Threat</div>
            </div>
          </div>
          
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '2rem', marginTop: '3rem' }}>
            {stats.disease_distribution && stats.disease_distribution.length > 0 && (
              <div style={{ padding: '1rem', border: '1px solid var(--color-border)', borderRadius: '12px' }}>
                <h3 style={{ textAlign: 'center', marginBottom: '1rem', color: 'var(--color-text)' }}>Pathogen Distribution</h3>
                <div style={{ width: '100%', height: 300 }}>
                  <ResponsiveContainer>
                    <PieChart>
                      <Pie data={stats.disease_distribution} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={100} label>
                        {stats.disease_distribution.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                        ))}
                      </Pie>
                      <Tooltip />
                    </PieChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}
            {stats.yield_distribution && stats.yield_distribution.length > 0 && (
              <div style={{ padding: '1rem', border: '1px solid var(--color-border)', borderRadius: '12px' }}>
                <h3 style={{ textAlign: 'center', marginBottom: '1rem', color: 'var(--color-text)' }}>Average Yield by Crop</h3>
                <div style={{ width: '100%', height: 300 }}>
                  <ResponsiveContainer>
                    <BarChart data={stats.yield_distribution}>
                      <XAxis dataKey="name" />
                      <YAxis />
                      <Tooltip />
                      <Bar dataKey="avg_yield" fill="var(--color-primary)" radius={[4, 4, 0, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;
