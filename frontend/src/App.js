import { useEffect, useRef, useState } from 'react';
import './App.css';

const API_BASE = process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000';
const LIVE_INTERVAL_MS = 900;

function App() {
  const [mode, setMode] = useState('image');
  const [image, setImage] = useState(null);
  const [imagePreviewUrl, setImagePreviewUrl] = useState('');
  const [cards, setCards] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [error, setError] = useState('');
  const [isDetecting, setIsDetecting] = useState(false);
  const [isLiveActive, setIsLiveActive] = useState(false);
  const [processingMs, setProcessingMs] = useState(null);
  const [frameSize, setFrameSize] = useState({ width: 1, height: 1 });

  const videoRef = useRef(null);
  const streamRef = useRef(null);
  const captureCanvasRef = useRef(null);
  const inFlightRef = useRef(false);

  useEffect(() => {
    return () => {
      stopCamera();
      if (imagePreviewUrl) {
        URL.revokeObjectURL(imagePreviewUrl);
      }
    };
  }, [imagePreviewUrl]);

  useEffect(() => {
    if (mode !== 'live') {
      setIsLiveActive(false);
      stopCamera();
      return undefined;
    }

    startCamera();
    return () => {
      stopCamera();
    };
  }, [mode]);

  useEffect(() => {
    if (!isLiveActive || mode !== 'live') {
      return undefined;
    }

    const timer = window.setInterval(() => {
      detectCurrentFrame();
    }, LIVE_INTERVAL_MS);

    return () => {
      window.clearInterval(timer);
    };
  }, [isLiveActive, mode]);

  const startCamera = async () => {
    setError('');

    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: 'environment' },
        audio: false,
      });

      streamRef.current = stream;
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
      }
    } catch (cameraError) {
      setError('Camera access failed. Check browser permissions and try again.');
    }
  };

  const stopCamera = () => {
    if (!streamRef.current) {
      return;
    }

    streamRef.current.getTracks().forEach((track) => track.stop());
    streamRef.current = null;
    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }
  };

  const runDetection = async (fileToUpload, source) => {
    if (!fileToUpload) {
      setError('Choose an image or enable the live camera feed first.');
      return;
    }

    setError('');
    setIsDetecting(true);

    const formData = new FormData();
    formData.append('file', fileToUpload);
    formData.append('source', source);

    try {
      const response = await fetch(`${API_BASE}/scan/detect`, {
        method: 'POST',
        body: formData,
      });

      const payload = await response.json();
      if (!response.ok) {
        throw new Error(payload.detail || 'Detection failed');
      }

      setCards(payload.cards || []);
      setAlerts(payload.alerts || []);
      setProcessingMs(payload.processing_ms || null);
      setFrameSize({
        width: payload.image_width || 1,
        height: payload.image_height || 1,
      });
    } catch (requestError) {
      setCards([]);
      setAlerts([]);
      setProcessingMs(null);
      setError(requestError.message || 'Detection failed');
    } finally {
      setIsDetecting(false);
    }
  };

  const handleImageSelection = (event) => {
    const file = event.target.files?.[0];
    if (!file) {
      return;
    }

    if (imagePreviewUrl) {
      URL.revokeObjectURL(imagePreviewUrl);
    }

    setImage(file);
    setImagePreviewUrl(URL.createObjectURL(file));
    setCards([]);
    setAlerts([]);
    setError('');
  };

  const handleImageUpload = async () => {
    await runDetection(image, 'image');
  };

  const detectCurrentFrame = async () => {
    if (inFlightRef.current || !videoRef.current || !captureCanvasRef.current) {
      return;
    }

    const video = videoRef.current;
    if (!video.videoWidth || !video.videoHeight) {
      return;
    }

    inFlightRef.current = true;

    const canvas = captureCanvasRef.current;
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const context = canvas.getContext('2d');
    context.drawImage(video, 0, 0, canvas.width, canvas.height);

    const frameBlob = await new Promise((resolve) => {
      canvas.toBlob(resolve, 'image/jpeg', 0.9);
    });

    if (frameBlob) {
      const frameFile = new File([frameBlob], 'live-frame.jpg', { type: 'image/jpeg' });
      await runDetection(frameFile, 'video_frame');
    }

    inFlightRef.current = false;
  };

  const renderBoxes = () => (
    <div className="overlay-layer">
      {cards.map((card, index) => {
        const style = {
          left: `${(card.bbox.x1 / frameSize.width) * 100}%`,
          top: `${(card.bbox.y1 / frameSize.height) * 100}%`,
          width: `${((card.bbox.x2 - card.bbox.x1) / frameSize.width) * 100}%`,
          height: `${((card.bbox.y2 - card.bbox.y1) / frameSize.height) * 100}%`,
        };

        return (
          <div className="detection-box" key={`${card.label}-${index}`} style={style}>
            <span className="detection-tag">
              {card.label} {(card.detection_confidence * 100).toFixed(0)}%
            </span>
          </div>
        );
      })}
    </div>
  );

  return (
    <div className="app-shell">
      <canvas className="hidden-canvas" ref={captureCanvasRef} />

      <section className="hero-panel">
        <div className="hero-copy">
          <p className="eyebrow">Production Detector Upgrade</p>
          <h1>Detect cards from still images and live camera frames.</h1>
          <p className="hero-text">
            This view is detection-first: box placement, live frame analysis, and operator guidance.
            OCR and card lookup can layer on top once the detector is stable.
          </p>
        </div>

        <div className="status-card">
          <div>
            <span className="status-label">Mode</span>
            <strong>{mode === 'image' ? 'Still image' : 'Live video'}</strong>
          </div>
          <div>
            <span className="status-label">Detections</span>
            <strong>{cards.length}</strong>
          </div>
          <div>
            <span className="status-label">Latency</span>
            <strong>{processingMs ? `${processingMs.toFixed(1)} ms` : 'Waiting'}</strong>
          </div>
        </div>
      </section>

      {(error || alerts.length > 0) && (
        <section className="message-stack">
          {error ? <div className="message error">{error}</div> : null}
          {alerts.map((alert, index) => (
            <div className={`message ${alert.level}`} key={`${alert.message}-${index}`}>
              <strong>{alert.message}</strong>
              {alert.suggestion ? <span>{alert.suggestion}</span> : null}
            </div>
          ))}
        </section>
      )}

      <section className="control-grid">
        <div className="panel">
          <div className="mode-switcher">
            <button
              className={mode === 'image' ? 'mode-button active' : 'mode-button'}
              onClick={() => setMode('image')}
              type="button"
            >
              Still Image
            </button>
            <button
              className={mode === 'live' ? 'mode-button active' : 'mode-button'}
              onClick={() => setMode('live')}
              type="button"
            >
              Live Video
            </button>
          </div>

          {mode === 'image' ? (
            <div className="control-block">
              <input accept="image/*" type="file" onChange={handleImageSelection} />
              <button
                className="primary-button"
                disabled={!image || isDetecting}
                onClick={handleImageUpload}
                type="button"
              >
                {isDetecting ? 'Detecting...' : 'Run Detection'}
              </button>
            </div>
          ) : (
            <div className="control-block">
              <button
                className="primary-button"
                disabled={isDetecting}
                onClick={detectCurrentFrame}
                type="button"
              >
                {isDetecting ? 'Detecting...' : 'Analyze Current Frame'}
              </button>
              <button
                className={isLiveActive ? 'secondary-button active' : 'secondary-button'}
                onClick={() => setIsLiveActive((current) => !current)}
                type="button"
              >
                {isLiveActive ? 'Pause Auto Detect' : 'Start Auto Detect'}
              </button>
            </div>
          )}
        </div>

        <div className="panel results-panel">
          <div className="preview-stage">
            {mode === 'image' ? (
              imagePreviewUrl ? (
                <div className="media-frame">
                  <img
                    alt="Selected card input"
                    className="preview-image"
                    onLoad={(event) => {
                      setFrameSize({
                        width: event.target.naturalWidth,
                        height: event.target.naturalHeight,
                      });
                    }}
                    src={imagePreviewUrl}
                  />
                  {renderBoxes()}
                </div>
              ) : (
                <div className="empty-state">Choose an image to preview detections here.</div>
              )
            ) : (
              <div className="media-frame live-frame">
                <video
                  autoPlay
                  className="preview-video"
                  muted
                  onLoadedMetadata={(event) => {
                    setFrameSize({
                      width: event.target.videoWidth || 1,
                      height: event.target.videoHeight || 1,
                    });
                  }}
                  playsInline
                  ref={videoRef}
                />
                {renderBoxes()}
              </div>
            )}
          </div>

          <div className="results-list">
            <h2>Detections</h2>
            {cards.length === 0 ? (
              <p className="empty-copy">No detections yet.</p>
            ) : (
              cards.map((card, index) => (
                <div className="result-row" key={`${card.label}-${index}`}>
                  <div>
                    <strong>{card.label}</strong>
                    <p>Confidence {(card.detection_confidence * 100).toFixed(1)}%</p>
                  </div>
                  <div className="result-coords">
                    {Math.round(card.bbox.x1)},{Math.round(card.bbox.y1)} to {Math.round(card.bbox.x2)},{Math.round(card.bbox.y2)}
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </section>
    </div>
  );
}

export default App;