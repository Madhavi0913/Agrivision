import { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import './styles/design-system.css';

import Navbar from './components/Navbar';
import Dashboard from './pages/Dashboard';
import DiseaseScanner from './pages/DiseaseScanner';
import YieldPredictor from './pages/YieldPredictor';
import HistoryTracker from './pages/HistoryTracker';
import Login from './pages/Login';
import Register from './pages/Register';

// Move ProtectedRoute outside so it doesn't cause re-mounts
const ProtectedRoute = ({ user, children }) => {
  if (!user) {
    return <Navigate to="/login" replace />;
  }
  return children;
};

function App() {
  const [user, setUser] = useState(null);

  useEffect(() => {
    const storedUserId = localStorage.getItem('userId');
    const storedUserName = localStorage.getItem('userName');
    if (storedUserId && storedUserName) {
      setUser({ id: storedUserId, name: storedUserName });
    }
  }, []);

  const handleLogin = (name, id) => {
    setUser({ id, name });
  };

  const handleLogout = () => {
    localStorage.removeItem('userId');
    localStorage.removeItem('userName');
    setUser(null);
  };

  return (
    <Router>
      <div 
        className="app-container" 
        style={{
          minHeight: '100vh',
          backgroundImage: 'linear-gradient(rgba(244, 246, 244, 0.4), rgba(244, 246, 244, 0.4)), url("/bg.png")',
          backgroundSize: 'cover',
          backgroundPosition: 'center',
          backgroundAttachment: 'fixed',
        }}
      >
        {user && <Navbar user={user} onLogout={handleLogout} />}
        {!user && (
           <header style={{ padding: '1rem 2rem', background: 'rgba(255,255,255,0.8)', backdropFilter: 'blur(10px)', borderBottom: '1px solid var(--color-border)', textAlign: 'center' }}>
             <h1 style={{ color: 'var(--color-primary-dark)', margin: 0 }}>Agrivision</h1>
           </header>
        )}
        
        <main className="container">
          <Routes>
            <Route path="/login" element={!user ? <Login onLogin={handleLogin} /> : <Navigate to="/" />} />
            <Route path="/register" element={!user ? <Register onLogin={handleLogin} /> : <Navigate to="/" />} />
            
            <Route path="/" element={<ProtectedRoute user={user}><Dashboard user={user} /></ProtectedRoute>} />
            <Route path="/disease" element={<ProtectedRoute user={user}><DiseaseScanner user={user} /></ProtectedRoute>} />
            <Route path="/yield" element={<ProtectedRoute user={user}><YieldPredictor user={user} /></ProtectedRoute>} />
            <Route path="/history" element={<ProtectedRoute user={user}><HistoryTracker user={user} /></ProtectedRoute>} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
