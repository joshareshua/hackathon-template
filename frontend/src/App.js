import React, { useState } from 'react';

function App() {
  const [currentPage, setCurrentPage] = useState('landing');
  const [items, setItems] = useState([
    { id: 1, name: 'Innovation Score', value: 95, category: 'Tech' },
    { id: 2, name: 'Team Synergy', value: 88, category: 'Social' },
    { id: 3, name: 'User Impact', value: 92, category: 'Product' },
    { id: 4, name: 'Market Potential', value: 87, category: 'Business' }
  ]);
  const [newItemName, setNewItemName] = useState('');
  const [newItemValue, setNewItemValue] = useState('');

  const styles = {
    container: {
      background: 'linear-gradient(135deg, #0f172a 0%, #1e293b 100%)',
      minHeight: '100vh',
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: 'center',
      textAlign: 'center',
      padding: '2rem',
      fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif',
      color: 'white'
    },
    title: {
      fontSize: '4rem',
      fontWeight: 'bold',
      marginBottom: '2rem',
      background: 'linear-gradient(135deg, #6366f1, #8b5cf6, #ec4899)',
      WebkitBackgroundClip: 'text',
      WebkitTextFillColor: 'transparent',
      backgroundClip: 'text'
    },
    subtitle: {
      fontSize: '1.5rem',
      marginBottom: '3rem',
      color: '#94a3b8',
      maxWidth: '600px'
    },
    button: {
      padding: '1rem 2rem',
      fontSize: '1.2rem',
      background: 'linear-gradient(135deg, #6366f1, #8b5cf6)',
      border: 'none',
      borderRadius: '50px',
      color: 'white',
      cursor: 'pointer',
      fontWeight: '600',
      transition: 'transform 0.2s ease'
    },
    dashboardContainer: {
      background: '#0f172a',
      minHeight: '100vh',
      padding: '2rem',
      color: 'white',
      fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif'
    },
    nav: {
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      marginBottom: '3rem'
    },
    dashboardTitle: {
      fontSize: '2.5rem',
      fontWeight: 'bold',
      background: 'linear-gradient(135deg, #6366f1, #8b5cf6)',
      WebkitBackgroundClip: 'text',
      WebkitTextFillColor: 'transparent',
      backgroundClip: 'text'
    },
    backButton: {
      padding: '0.75rem 1.5rem',
      background: '#1e293b',
      border: 'none',
      borderRadius: '12px',
      color: 'white',
      cursor: 'pointer',
      fontSize: '1rem'
    },
    grid: {
      display: 'grid',
      gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))',
      gap: '2rem',
      marginBottom: '3rem'
    },
    card: {
      background: '#1e293b',
      padding: '2rem',
      borderRadius: '16px',
      boxShadow: '0 10px 30px rgba(0, 0, 0, 0.2)'
    },
    statNumber: {
      fontSize: '3rem',
      fontWeight: 'bold',
      color: '#6366f1',
      margin: '0.5rem 0'
    },
    statLabel: {
      color: '#94a3b8',
      fontSize: '1rem'
    },
    input: {
      width: '100%',
      padding: '1rem',
      marginBottom: '1rem',
      background: '#0f172a',
      border: 'none',
      borderRadius: '8px',
      color: 'white',
      fontSize: '1rem',
      outline: 'none'
    },
    addButton: {
      width: '100%',
      padding: '1rem',
      background: '#6366f1',
      border: 'none',
      borderRadius: '8px',
      color: 'white',
      fontSize: '1rem',
      cursor: 'pointer',
      fontWeight: '600'
    },
    itemCard: {
      background: '#0f172a',
      padding: '1rem',
      borderRadius: '8px',
      marginBottom: '1rem',
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center'
    },
    deleteButton: {
      background: '#ef4444',
      border: 'none',
      borderRadius: '4px',
      color: 'white',
      padding: '0.5rem',
      cursor: 'pointer'
    }
  };

  const addItem = () => {
    if (!newItemName || !newItemValue) return;
    
    const newItem = {
      id: Date.now(),
      name: newItemName,
      value: parseInt(newItemValue),
      category: 'Custom'
    };
    
    setItems(prev => [...prev, newItem]);
    setNewItemName('');
    setNewItemValue('');
  };

  const deleteItem = (id) => {
    setItems(prev => prev.filter(item => item.id !== id));
  };

  if (currentPage === 'landing') {
    return (
      <div style={styles.container}>
        <div style={{ fontSize: '4rem', marginBottom: '1rem' }}>✨</div>
        <h1 style={styles.title}>HackWin</h1>
        <p style={styles.subtitle}>
          The ultimate hackathon template. Build, adapt, and win in record time.
        </p>
        <button 
          style={styles.button}
          onClick={() => setCurrentPage('dashboard')}
          onMouseOver={(e) => e.target.style.transform = 'scale(1.05)'}
          onMouseOut={(e) => e.target.style.transform = 'scale(1)'}
        >
          Launch Dashboard →
        </button>
      </div>
    );
  }

  return (
    <div style={styles.dashboardContainer}>
      <div style={styles.nav}>
        <h1 style={styles.dashboardTitle}>HackWin Dashboard</h1>
        <button 
          style={styles.backButton}
          onClick={() => setCurrentPage('landing')}
        >
          ← Home
        </button>
      </div>
      
      {/* Stats Grid */}
      <div style={styles.grid}>
        <div style={styles.card}>
          <div style={styles.statNumber}>{items.length}</div>
          <div style={styles.statLabel}>Total Items</div>
        </div>
        <div style={styles.card}>
          <div style={styles.statNumber}>
            {Math.round(items.reduce((acc, item) => acc + item.value, 0) / items.length) || 0}
          </div>
          <div style={styles.statLabel}>Average Score</div>
        </div>
        <div style={styles.card}>
          <div style={styles.statNumber}>
            {new Set(items.map(item => item.category)).size}
          </div>
          <div style={styles.statLabel}>Categories</div>
        </div>
      </div>

      {/* Main Content */}
      <div style={styles.grid}>
        {/* Add Item Form */}
        <div style={styles.card}>
          <h3 style={{ color: '#6366f1', marginBottom: '1rem' }}>Add New Item</h3>
          <input
            style={styles.input}
            type="text"
            placeholder="Item name"
            value={newItemName}
            onChange={(e) => setNewItemName(e.target.value)}
          />
          <input
            style={styles.input}
            type="number"
            placeholder="Value (0-100)"
            value={newItemValue}
            onChange={(e) => setNewItemValue(e.target.value)}
          />
          <button style={styles.addButton} onClick={addItem}>
            Add Item
          </button>
        </div>

        {/* Items List */}
        <div style={styles.card}>
          <h3 style={{ color: '#8b5cf6', marginBottom: '1rem' }}>All Items</h3>
          {items.map((item) => (
            <div key={item.id} style={styles.itemCard}>
              <div>
                <div style={{ fontWeight: 'bold' }}>{item.name}</div>
                <div style={{ color: '#94a3b8', fontSize: '0.9rem' }}>
                  {item.category} • Score: {item.value}
                </div>
              </div>
              <button 
                style={styles.deleteButton}
                onClick={() => deleteItem(item.id)}
              >
                ×
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default App;