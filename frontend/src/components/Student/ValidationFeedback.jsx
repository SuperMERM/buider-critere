import React from 'react';

/**
 * Composant pour afficher le feedback après validation
 */
const ValidationFeedback = ({ result, onRetry, onViewReference }) => {
  if (!result) return null;

  const getScoreColor = (score) => {
    if (score >= 90) return '#28a745';
    if (score >= 75) return '#17a2b8';
    if (score >= 50) return '#f39c12';
    return '#c03b2b';
  };

  const getScoreEmoji = (score) => {
    if (score >= 90) return '🎉';
    if (score >= 75) return '✅';
    if (score >= 50) return '⚠️';
    return '❌';
  };

  return (
    <div className="validation-feedback">
      {/* Score principal */}
      <div className="score-card" style={{ borderColor: getScoreColor(result.score) }}>
        <div className="score-emoji">{getScoreEmoji(result.score)}</div>
        <div className="score-value" style={{ color: getScoreColor(result.score) }}>
          {result.score}/100
        </div>
        <div className="score-label">Score</div>
      </div>

      {/* Feedback détaillé */}
      <div className="feedback-details">
        <h3>📊 Résultat détaillé</h3>
        
        {/* Feedback textuel */}
        <div className="feedback-text">
          {result.feedback.split('\n').map((line, index) => (
            <p key={index}>{line}</p>
          ))}
        </div>

        {/* Détails techniques */}
        <div className="technical-details">
          <div className="detail-section">
            <h4>🎯 Croix de centrage</h4>
            <div className="detail-item">
              <span>Statut:</span>
              <span className={result.croixValide ? 'valid' : 'invalid'}>
                {result.croixValide ? '✓ Valide' : '✗ À ajuster'}
              </span>
            </div>
            <div className="detail-item">
              <span>Distance:</span>
              <span>{result.croixDistance.toFixed(1)} px</span>
            </div>
          </div>

          <div className="detail-section">
            <h4>📐 Diaphragme</h4>
            <div className="detail-item">
              <span>Statut global:</span>
              <span className={result.diaphragmeValide ? 'valid' : 'invalid'}>
                {result.diaphragmeValide ? '✓ Valide' : '✗ À ajuster'}
              </span>
            </div>
            
            <div className="diaphragm-sides">
              {Object.entries(result.diaphragmeDetails).map(([side, data]) => (
                <div key={side} className="side-detail">
                  <span className="side-name">
                    {side === 'top' ? 'Haut' : 
                     side === 'bottom' ? 'Bas' :
                     side === 'left' ? 'Gauche' : 'Droit'}:
                  </span>
                  <span className={data.valid ? 'valid' : 'invalid'}>
                    {data.valid ? '✓' : '✗'}
                  </span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* Actions */}
      <div className="feedback-actions">
        <button className="btn-retry" onClick={onRetry}>
          🔄 Réessayer
        </button>
        <button className="btn-reference" onClick={onViewReference}>
          🔍 Voir l'image de référence
        </button>
      </div>

      <style jsx>{`
        .validation-feedback {
          padding: 20px;
          background: #2a2a2a;
          border-radius: 10px;
          margin-top: 20px;
        }

        .score-card {
          text-align: center;
          padding: 30px;
          background: #3a3a3a;
          border-radius: 10px;
          border: 4px solid;
          margin-bottom: 20px;
        }

        .score-emoji {
          font-size: 48px;
          margin-bottom: 10px;
        }

        .score-value {
          font-size: 56px;
          font-weight: bold;
          margin: 10px 0;
        }

        .score-label {
          font-size: 18px;
          color: #aaa;
        }

        .feedback-details {
          background: #3a3a3a;
          padding: 20px;
          border-radius: 8px;
          margin-bottom: 20px;
        }

        .feedback-details h3 {
          color: #ff6b6b;
          margin-top: 0;
        }

        .feedback-text {
          background: #2a2a2a;
          padding: 15px;
          border-radius: 5px;
          margin-bottom: 20px;
          white-space: pre-line;
          line-height: 1.6;
        }

        .feedback-text p {
          margin: 8px 0;
        }

        .technical-details {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 15px;
        }

        .detail-section {
          background: #2a2a2a;
          padding: 15px;
          border-radius: 5px;
        }

        .detail-section h4 {
          color: #3498db;
          margin-top: 0;
          margin-bottom: 15px;
          font-size: 16px;
        }

        .detail-item {
          display: flex;
          justify-content: space-between;
          padding: 8px 0;
          border-bottom: 1px solid #444;
        }

        .detail-item:last-child {
          border-bottom: none;
        }

        .valid {
          color: #28a745;
          font-weight: bold;
        }

        .invalid {
          color: #c03b2b;
          font-weight: bold;
        }

        .diaphragm-sides {
          margin-top: 10px;
        }

        .side-detail {
          display: flex;
          justify-content: space-between;
          padding: 6px 0;
          font-size: 14px;
        }

        .side-name {
          color: #aaa;
        }

        .feedback-actions {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 15px;
        }

        .feedback-actions button {
          padding: 15px;
          border: none;
          border-radius: 5px;
          font-size: 16px;
          font-weight: bold;
          cursor: pointer;
          transition: all 0.2s;
        }

        .btn-retry {
          background: #f39c12;
          color: white;
        }

        .btn-retry:hover {
          background: #e67e22;
          transform: translateY(-2px);
        }

        .btn-reference {
          background: #3498db;
          color: white;
        }

        .btn-reference:hover {
          background: #2980b9;
          transform: translateY(-2px);
        }

        @media (max-width: 768px) {
          .technical-details {
            grid-template-columns: 1fr;
          }

          .feedback-actions {
            grid-template-columns: 1fr;
          }
        }
      `}</style>
    </div>
  );
};

export default ValidationFeedback;