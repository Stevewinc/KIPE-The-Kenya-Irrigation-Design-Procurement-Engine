import React, { useState } from 'react';
import MapView from './components/MapView';
import CropForm from './components/CropForm';
import ResultsChart from './components/ResultsChart';
import { calculateCWR } from './services/api';
import './App.css';

function App() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleCalculate = async (formData) => {
    setLoading(true);
    setError(null);
    try {
      const data = await calculateCWR(formData);
      setResult(data);
    } catch (err) {
      setError(err.message || 'Calculation failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header>
        <h1>KIPE – Kenya Irrigation Design Engine</h1>
      </header>
      <main>
        <MapView />
        <CropForm onSubmit={handleCalculate} />
        {loading && <div className="spinner">Calculating...</div>}
        {error && <div className="error">❌ {error}</div>}
        {result && <ResultsChart cwr={result.cwr_mm} />}
      </main>
    </div>
  );
}

export default App;