import { useState, useEffect } from 'react';
import { Upload, AlertCircle, CheckCircle, Leaf, Download } from 'lucide-react';
import axios from 'axios';
import jsPDF from 'jspdf';
import html2canvas from 'html2canvas';

const DiseaseScanner = ({ user }) => {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleDragOver = (e) => {
    e.preventDefault();
  };

  const handleDrop = (e) => {
    e.preventDefault();
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFileSelect(e.dataTransfer.files[0]);
    }
  };

  const handleFileSelect = (uploadedFile) => {
    setFile(uploadedFile);
    setPreview(URL.createObjectURL(uploadedFile));
    setResult(null);
  };

  const scanImage = async () => {
    if (!file) return;
    setLoading(true);
    
    const formData = new FormData();
    formData.append('file', file);
    if (user?.id) {
      formData.append('user_id', user.id);
    }

    try {
      // Use dynamic hostname to allow mobile LAN testing
      const response = await axios.post(`http://${window.location.hostname}:8000/api/disease/predict`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setResult(response.data);
    } catch (error) {
      console.error("Error scanning image", error);
      alert("Failed to scan image. Is backend running?");
    } finally {
      setLoading(false);
    }
  };

  const generatePDF = async () => {
    const element = document.getElementById('report-capture');
    if (!element) return;
    
    // Temporarily hide the download button from the PDF capture
    const dlBtn = document.getElementById('dl-btn');
    if(dlBtn) dlBtn.style.display = 'none';

    try {
      const canvas = await html2canvas(element, { scale: 2 });
      const imgData = canvas.toDataURL('image/png');
      const pdf = new jsPDF('p', 'mm', 'a4');
      const pdfWidth = pdf.internal.pageSize.getWidth();
      const pdfHeight = (canvas.height * pdfWidth) / canvas.width;
      
      pdf.addImage(imgData, 'PNG', 0, 0, pdfWidth, pdfHeight);
      pdf.save(`Agrivision_Report_${result.disease_name.replace(/ /g, '_')}.pdf`);
    } catch (e) {
      console.error("PDF generation failed:", e);
    } finally {
      if(dlBtn) dlBtn.style.display = 'flex';
    }
  };

  return (
    <div className="animate-fade-in" style={{ padding: '2rem 0', maxWidth: '1200px', margin: '0 auto' }}>
      <h1 style={{ fontSize: '2.5rem', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
        <Leaf size={32} color="var(--color-primary)" />
        Crop Disease Scanner
      </h1>
      <p style={{ color: 'var(--color-text-light)', marginBottom: '2rem' }}>
        Powered by Deep Learning. Upload an image of an affected plant leaf to receive an instant diagnosis.
      </p>

      <div style={{ 
        display: 'flex', 
        flexDirection: 'row',
        flexWrap: 'wrap',
        justifyContent: 'center',
        gap: '2rem', 
        alignItems: 'flex-start' 
      }}>
        <div className="card glass" style={{ marginBottom: '0', flex: result ? '1 1 400px' : '1 1 800px', maxWidth: '800px', width: '100%' }}>
        <div 
          style={{
            border: '2px dashed var(--color-primary)',
            borderRadius: 'var(--radius-md)',
            padding: '4rem 2rem',
            textAlign: 'center',
            backgroundColor: 'rgba(46, 125, 50, 0.02)',
            cursor: 'pointer',
            position: 'relative'
          }}
          onDragOver={handleDragOver}
          onDrop={handleDrop}
          onClick={() => document.getElementById('fileUpload').click()}
        >
          <input 
            type="file" 
            id="fileUpload" 
            style={{ display: 'none' }} 
            accept="image/*"
            capture="environment"
            onChange={(e) => e.target.files && handleFileSelect(e.target.files[0])}
          />
          
          {preview ? (
            <img src={preview} alt="Preview" style={{ maxHeight: '300px', maxWidth: '100%', borderRadius: '8px' }} />
          ) : (
            <>
              <Upload size={48} color="var(--color-primary)" style={{ marginBottom: '1rem', opacity: 0.7 }} />
              <h3 style={{ marginBottom: '0.5rem' }}>Click or Drag Image Here</h3>
              <p style={{ color: 'var(--color-text-light)', fontSize: '0.9rem' }}>Supports JPG, PNG (Max 5MB)</p>
            </>
          )}
        </div>

        {file && (
          <div style={{ marginTop: '1.5rem', textAlign: 'center' }}>
            <button 
              className="btn btn-primary" 
              onClick={(e) => { e.stopPropagation(); scanImage(); }}
              disabled={loading}
              style={{ padding: '1rem 3rem', fontSize: '1.1rem' }}
            >
              {loading ? 'Analyzing with Core ML...' : 'Analyze Pathology'}
            </button>
          </div>
        )}
      </div>

      {result && (
        <div id="report-capture" className="card animate-fade-in" style={{ backgroundColor: '#fff', borderLeft: '6px solid var(--color-primary)', position: 'relative', flex: '1 1 500px', width: '100%' }}>
          
          <button id="dl-btn" onClick={generatePDF} className="btn btn-outline" style={{ position: 'absolute', top: '1.5rem', right: '1.5rem', padding: '0.5rem 1rem', fontSize: '0.9rem' }}>
            <Download size={18} /> Export PDF
          </button>

          <h2 style={{ fontSize: '1.8rem', marginBottom: '1rem', color: 'var(--color-primary-dark)', paddingRight: '120px' }}>
            {result.disease_name}
          </h2>
          <div style={{ display: 'flex', gap: '2rem', marginBottom: '1.5rem' }}>
            <span style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontWeight: 600 }}>
               {result.severity === 'None' ? <CheckCircle color="green" /> : <AlertCircle color="red" />}
               Severity: {result.severity}
            </span>
            <span style={{ fontWeight: 600 }}>
              Confidence: {(result.confidence * 100).toFixed(1)}%
            </span>
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1.5rem' }}>
            <div>
              <h3 style={{ borderBottom: '1px solid #eee', paddingBottom: '0.5rem', marginBottom: '1rem' }}>Standard Treatments</h3>
              <ul style={{ paddingLeft: '1.2rem', color: 'var(--color-text-light)' }}>
                {result.treatments.map((t, i) => <li key={i} style={{ marginBottom: '0.5rem' }}>{t}</li>)}
              </ul>
            </div>
            <div>
              <h3 style={{ borderBottom: '1px solid #eee', paddingBottom: '0.5rem', marginBottom: '1rem' }}>Organic / Natural</h3>
              <ul style={{ paddingLeft: '1.2rem', color: 'var(--color-text-light)' }}>
                {result.organic_methods.map((t, i) => <li key={i} style={{ marginBottom: '0.5rem' }}>{t}</li>)}
              </ul>
            </div>
            {result.chemical_treatments && (
              <div>
                <h3 style={{ borderBottom: '1px solid #eee', paddingBottom: '0.5rem', marginBottom: '1rem', color: '#d32f2f' }}>Chemical Controls</h3>
                <ul style={{ paddingLeft: '1.2rem', color: 'var(--color-text-light)' }}>
                  {result.chemical_treatments.map((t, i) => <li key={i} style={{ marginBottom: '0.5rem' }}>{t}</li>)}
                </ul>
              </div>
            )}
          </div>
        </div>
      )}
      </div>
    </div>
  );
};

export default DiseaseScanner;
