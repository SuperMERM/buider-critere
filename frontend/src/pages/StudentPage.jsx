import React, { useState } from 'react';
import StudentCanvas from '../components/Student/StudentCanvas';
import ValidationFeedback from '../components/Student/ValidationFeedback';
import { validatePositioning } from '../services/api';

const StudentPage = () => {
  const [validationResult, setValidationResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);

  const handleValidate = async (data) => {
    setIsLoading(true);
    try {
      const result = await validatePositioning(
        'demo-case',
        data.croixPosition,
        data.diaphragmePosition
      );
      setValidationResult(result);
    } catch (error) {
      console.error('Erreur:', error);
      alert('Erreur lors de la validation. Vérifiez que le backend est lancé.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleRetry = () => {
    setValidationResult(null);
  };

  return (
    <div style={{ padding: '20px' }}>
      <h1 style={{ textAlign: 'center', color: '#ff6b6b', marginBottom: '30px' }}>
        📐 Positioning Builder - Mode Étudiant
      </h1>

      {isLoading && (
        <div style={{ textAlign: 'center', padding: '20px', fontSize: '18px' }}>
          ⏳ Validation en cours...
        </div>
      )}

      {!validationResult && !isLoading && (
        <StudentCanvas onValidate={handleValidate} />
      )}

      {validationResult && (
        <ValidationFeedback 
          result={validationResult}
          onRetry={handleRetry}
          onViewReference={() => alert('Image de référence à venir')}
        />
      )}
    </div>
  );
};

export default StudentPage;