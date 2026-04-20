import { Link, useLocation } from 'react-router-dom';
import { Leaf, Scan, Activity, History } from 'lucide-react';
import '../styles/design-system.css';

const Navbar = ({ user, onLogout }) => {
  const location = useLocation();

  const isActive = (path) => location.pathname === path;

  return (
    <nav className="glass" style={{ padding: '1rem', position: 'sticky', top: 0, zIndex: 100 }}>
      <div className="container" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: 0 }}>
        <Link to="/" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', textDecoration: 'none', color: 'var(--color-primary-dark)' }}>
          <Leaf size={32} color="var(--color-primary)" />
          <span style={{ fontSize: '1.5rem', fontWeight: 800, letterSpacing: '-0.5px' }}>AGRIVISION</span>
        </Link>
        
        <div style={{ display: 'flex', gap: '1.5rem', alignItems: 'center' }}>
          <Link to="/" style={getNavStyle(isActive('/'))}>
            <Activity size={18} /> Dashboard
          </Link>
          <Link to="/disease" style={getNavStyle(isActive('/disease'))}>
            <Scan size={18} /> Disease Scanner
          </Link>
          <Link to="/yield" style={getNavStyle(isActive('/yield'))}>
            <Leaf size={18} /> Yield Predictor
          </Link>
          <Link to="/history" style={getNavStyle(isActive('/history'))}>
            <History size={18} /> History
          </Link>
          
          {user && (
            <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginLeft: '1rem', paddingLeft: '1rem', borderLeft: '2px solid var(--color-border)' }}>
              <span style={{ fontWeight: 600, color: 'var(--color-primary-dark)' }}>Welcome, {user.name}</span>
              <button 
                onClick={onLogout} 
                className="btn btn-outline" 
                style={{ padding: '0.4rem 0.8rem', fontSize: '0.85rem' }}
              >
                Logout
              </button>
            </div>
          )}
        </div>
      </div>
    </nav>
  );
};

const getNavStyle = (active) => ({
  display: 'flex',
  alignItems: 'center',
  gap: '0.5rem',
  textDecoration: 'none',
  color: active ? 'var(--color-primary)' : 'var(--color-text)',
  fontWeight: active ? 600 : 500,
  borderBottom: active ? '3px solid var(--color-primary)' : '3px solid transparent',
  paddingBottom: '0.25rem',
  transition: 'all 0.2s',
});

export default Navbar;
