import React, { useState } from 'react';
import { Stage, Layer, Line, Rect, Circle } from 'react-konva';

const StudentCanvas = ({ onValidate }) => {
  const [crossPosition, setCrossPosition] = useState({ x: 400, y: 300 });
  const [diaphragm, setDiaphragm] = useState({
    top: 100,
    bottom: 500,
    left: 200,
    right: 600,
  });
  const [isDraggingCross, setIsDraggingCross] = useState(false);
  const [isDraggingDiaphragm, setIsDraggingDiaphragm] = useState(null);
  const [hoveredElement, setHoveredElement] = useState(null);

  const canvasWidth = 800;
  const canvasHeight = 600;

  const handleStageMouseMove = (e) => {
    const stage = e.target.getStage();
    const point = stage.getPointerPosition();

    if (isDraggingCross) {
      // Limiter aux bords du canvas
      const newX = Math.max(30, Math.min(canvasWidth - 30, point.x));
      const newY = Math.max(30, Math.min(canvasHeight - 30, point.y));
      setCrossPosition({ x: newX, y: newY });
    }

    if (isDraggingDiaphragm) {
      setDiaphragm(prev => {
        let newValue;
        
        if (isDraggingDiaphragm === 'left') {
          newValue = Math.max(0, Math.min(prev.right - 50, point.x));
          return { ...prev, left: newValue };
        } else if (isDraggingDiaphragm === 'right') {
          newValue = Math.max(prev.left + 50, Math.min(canvasWidth, point.x));
          return { ...prev, right: newValue };
        } else if (isDraggingDiaphragm === 'top') {
          newValue = Math.max(0, Math.min(prev.bottom - 50, point.y));
          return { ...prev, top: newValue };
        } else if (isDraggingDiaphragm === 'bottom') {
          newValue = Math.max(prev.top + 50, Math.min(canvasHeight, point.y));
          return { ...prev, bottom: newValue };
        }
        
        return prev;
      });
    }
  };

  const handleStageMouseUp = () => {
    setIsDraggingCross(false);
    setIsDraggingDiaphragm(null);
    document.body.style.cursor = 'default';
  };

  const handleValidate = () => {
    onValidate({
      croixPosition: crossPosition,
      diaphragmePosition: diaphragm,
    });
  };

  return (
    <div style={{ display: 'flex', gap: '20px', padding: '20px' }}>
      <div>
        <Stage
          width={canvasWidth}
          height={canvasHeight}
          onMouseMove={handleStageMouseMove}
          onMouseUp={handleStageMouseUp}
          style={{ 
            border: '2px solid #666', 
            background: '#3a3a3a',
            cursor: isDraggingCross || isDraggingDiaphragm ? 'grabbing' : 'default'
          }}
        >
          <Layer>
            {/* Ligne gauche du diaphragme */}
            <Line
              points={[diaphragm.left, 0, diaphragm.left, canvasHeight]}
              stroke={hoveredElement === 'left' ? "#00ff00" : "#00cc00"}
              strokeWidth={hoveredElement === 'left' ? 4 : 2}
              dash={[10, 5]}
              hitStrokeWidth={30}
              onMouseEnter={(e) => {
                setHoveredElement('left');
                e.target.getStage().container().style.cursor = 'ew-resize';
              }}
              onMouseLeave={(e) => {
                if (!isDraggingDiaphragm) {
                  setHoveredElement(null);
                  e.target.getStage().container().style.cursor = 'default';
                }
              }}
              onMouseDown={() => {
                setIsDraggingDiaphragm('left');
                document.body.style.cursor = 'ew-resize';
              }}
            />

            {/* Ligne droite du diaphragme */}
            <Line
              points={[diaphragm.right, 0, diaphragm.right, canvasHeight]}
              stroke={hoveredElement === 'right' ? "#00ff00" : "#00cc00"}
              strokeWidth={hoveredElement === 'right' ? 4 : 2}
              dash={[10, 5]}
              hitStrokeWidth={30}
              onMouseEnter={(e) => {
                setHoveredElement('right');
                e.target.getStage().container().style.cursor = 'ew-resize';
              }}
              onMouseLeave={(e) => {
                if (!isDraggingDiaphragm) {
                  setHoveredElement(null);
                  e.target.getStage().container().style.cursor = 'default';
                }
              }}
              onMouseDown={() => {
                setIsDraggingDiaphragm('right');
                document.body.style.cursor = 'ew-resize';
              }}
            />

            {/* Ligne haut du diaphragme */}
            <Line
              points={[0, diaphragm.top, canvasWidth, diaphragm.top]}
              stroke={hoveredElement === 'top' ? "#00ff00" : "#00cc00"}
              strokeWidth={hoveredElement === 'top' ? 4 : 2}
              dash={[10, 5]}
              hitStrokeWidth={30}
              onMouseEnter={(e) => {
                setHoveredElement('top');
                e.target.getStage().container().style.cursor = 'ns-resize';
              }}
              onMouseLeave={(e) => {
                if (!isDraggingDiaphragm) {
                  setHoveredElement(null);
                  e.target.getStage().container().style.cursor = 'default';
                }
              }}
              onMouseDown={() => {
                setIsDraggingDiaphragm('top');
                document.body.style.cursor = 'ns-resize';
              }}
            />

            {/* Ligne bas du diaphragme */}
            <Line
              points={[0, diaphragm.bottom, canvasWidth, diaphragm.bottom]}
              stroke={hoveredElement === 'bottom' ? "#00ff00" : "#00cc00"}
              strokeWidth={hoveredElement === 'bottom' ? 4 : 2}
              dash={[10, 5]}
              hitStrokeWidth={30}
              onMouseEnter={(e) => {
                setHoveredElement('bottom');
                e.target.getStage().container().style.cursor = 'ns-resize';
              }}
              onMouseLeave={(e) => {
                if (!isDraggingDiaphragm) {
                  setHoveredElement(null);
                  e.target.getStage().container().style.cursor = 'default';
                }
              }}
              onMouseDown={() => {
                setIsDraggingDiaphragm('bottom');
                document.body.style.cursor = 'ns-resize';
              }}
            />

            {/* Poignées visibles sur les lignes */}
            <Circle
              x={diaphragm.left}
              y={canvasHeight / 2}
              radius={8}
              fill="#00ff00"
              stroke="#fff"
              strokeWidth={2}
              onMouseEnter={(e) => e.target.getStage().container().style.cursor = 'ew-resize'}
              onMouseDown={() => setIsDraggingDiaphragm('left')}
            />
            <Circle
              x={diaphragm.right}
              y={canvasHeight / 2}
              radius={8}
              fill="#00ff00"
              stroke="#fff"
              strokeWidth={2}
              onMouseEnter={(e) => e.target.getStage().container().style.cursor = 'ew-resize'}
              onMouseDown={() => setIsDraggingDiaphragm('right')}
            />
            <Circle
              x={canvasWidth / 2}
              y={diaphragm.top}
              radius={8}
              fill="#00ff00"
              stroke="#fff"
              strokeWidth={2}
              onMouseEnter={(e) => e.target.getStage().container().style.cursor = 'ns-resize'}
              onMouseDown={() => setIsDraggingDiaphragm('top')}
            />
            <Circle
              x={canvasWidth / 2}
              y={diaphragm.bottom}
              radius={8}
              fill="#00ff00"
              stroke="#fff"
              strokeWidth={2}
              onMouseEnter={(e) => e.target.getStage().container().style.cursor = 'ns-resize'}
              onMouseDown={() => setIsDraggingDiaphragm('bottom')}
            />

            {/* Zone collimée */}
            <Rect
              x={diaphragm.left}
              y={diaphragm.top}
              width={diaphragm.right - diaphragm.left}
              height={diaphragm.bottom - diaphragm.top}
              fill="rgba(0, 255, 0, 0.1)"
              stroke="#00ff00"
              strokeWidth={1}
            />

            {/* Croix de centrage - Lignes */}
            <Line
              points={[
                crossPosition.x - 25, crossPosition.y,
                crossPosition.x + 25, crossPosition.y,
              ]}
              stroke={hoveredElement === 'cross' ? "#ff0000" : "#cc0000"}
              strokeWidth={hoveredElement === 'cross' ? 4 : 3}
              hitStrokeWidth={20}
              onMouseEnter={(e) => {
                setHoveredElement('cross');
                e.target.getStage().container().style.cursor = 'move';
              }}
              onMouseLeave={(e) => {
                if (!isDraggingCross) {
                  setHoveredElement(null);
                  e.target.getStage().container().style.cursor = 'default';
                }
              }}
              onMouseDown={() => {
                setIsDraggingCross(true);
                document.body.style.cursor = 'move';
              }}
            />
            <Line
              points={[
                crossPosition.x, crossPosition.y - 25,
                crossPosition.x, crossPosition.y + 25,
              ]}
              stroke={hoveredElement === 'cross' ? "#ff0000" : "#cc0000"}
              strokeWidth={hoveredElement === 'cross' ? 4 : 3}
              hitStrokeWidth={20}
              onMouseEnter={(e) => {
                setHoveredElement('cross');
                e.target.getStage().container().style.cursor = 'move';
              }}
              onMouseLeave={(e) => {
                if (!isDraggingCross) {
                  setHoveredElement(null);
                  e.target.getStage().container().style.cursor = 'default';
                }
              }}
              onMouseDown={() => {
                setIsDraggingCross(true);
                document.body.style.cursor = 'move';
              }}
            />

            {/* Centre de la croix - Zone cliquable large */}
            <Circle
              x={crossPosition.x}
              y={crossPosition.y}
              radius={15}
              fill={hoveredElement === 'cross' ? "rgba(255, 0, 0, 0.3)" : "rgba(255, 0, 0, 0.2)"}
              stroke="#ff0000"
              strokeWidth={2}
              onMouseEnter={(e) => {
                setHoveredElement('cross');
                e.target.getStage().container().style.cursor = 'move';
              }}
              onMouseLeave={(e) => {
                if (!isDraggingCross) {
                  setHoveredElement(null);
                  e.target.getStage().container().style.cursor = 'default';
                }
              }}
              onMouseDown={() => {
                setIsDraggingCross(true);
                document.body.style.cursor = 'move';
              }}
            />
          </Layer>
        </Stage>

        <div style={{ 
          marginTop: '10px', 
          padding: '10px', 
          background: '#3a3a3a', 
          borderRadius: '5px',
          fontSize: '12px',
          color: '#aaa'
        }}>
          <div><strong>Position croix:</strong> X: {Math.round(crossPosition.x)}, Y: {Math.round(crossPosition.y)}</div>
          <div><strong>Diaphragme:</strong> H: {Math.round(diaphragm.top)}, B: {Math.round(diaphragm.bottom)}, G: {Math.round(diaphragm.left)}, D: {Math.round(diaphragm.right)}</div>
        </div>
      </div>

      <div style={{ padding: '20px', background: '#3a3a3a', borderRadius: '8px', minWidth: '300px' }}>
        <h3 style={{ color: '#ff6b6b', marginTop: 0 }}>📋 Instructions</h3>
        <p style={{ marginBottom: '20px', lineHeight: '1.6' }}>
          Positionnez la croix de centrage et ajustez le diaphragme (collimation).
        </p>
        
        <div style={{ 
          padding: '15px', 
          background: '#2a2a2a', 
          borderRadius: '5px', 
          fontSize: '14px', 
          marginBottom: '20px',
          lineHeight: '1.8'
        }}>
          <p style={{ marginBottom: '10px' }}>
            <strong style={{ color: '#ff0000' }}>🎯 Croix rouge:</strong><br/>
            Cliquez sur le cercle central et déplacez
          </p>
          <p>
            <strong style={{ color: '#00ff00' }}>📐 Diaphragme vert:</strong><br/>
            Cliquez sur une ligne ou un cercle et déplacez
          </p>
        </div>

        <button 
          onClick={handleValidate}
          style={{
            width: '100%',
            padding: '15px',
            background: '#28a745',
            color: 'white',
            border: 'none',
            borderRadius: '5px',
            fontSize: '16px',
            fontWeight: 'bold',
            cursor: 'pointer'
          }}
          onMouseEnter={(e) => e.target.style.background = '#218838'}
          onMouseLeave={(e) => e.target.style.background = '#28a745'}
        >
          ✅ Valider mon positionnement
        </button>
      </div>
    </div>
  );
};

export default StudentCanvas;