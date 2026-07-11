import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

components = """
// ── MOOD TRACKER SCREEN ──────────────────────────────
function MoodTrackerScreen({ currentUser, onBack }) {
  const [moods, setMoods] = React.useState([]);
  const [emoji, setEmoji] = React.useState('😐');
  const [note, setNote] = React.useState('');
  const [loading, setLoading] = React.useState(true);

  React.useEffect(() => {
    fetch(`http://localhost:3001/api/mood/${currentUser}`)
      .then(r => r.json())
      .then(data => { setMoods(data || []); setLoading(false); })
      .catch(() => setLoading(false));
  }, [currentUser]);

  const handleSave = async (e) => {
    e.preventDefault();
    const newMood = { username: currentUser, date: new Date().toISOString(), emoji, note };
    try {
      await fetch('http://localhost:3001/api/mood', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(newMood)
      });
      setMoods([newMood, ...moods]);
      setNote('');
    } catch(err) { console.error(err); }
  };

  return (
    <div className="landing-screen" style={{ padding: '40px', alignItems: 'center' }}>
      <button onClick={onBack} style={{ alignSelf: 'flex-start', background: 'none', border: 'none', color: 'var(--text-dark)', fontSize: '16px', marginBottom: '20px', cursor: 'pointer' }}>← Kembali ke Chat</button>
      <div className="glass-card" style={{ width: '100%', maxWidth: '600px', padding: '30px', marginBottom: '30px' }}>
        <h2 style={{ fontFamily: "'Fraunces', serif", fontSize: '24px', color: 'var(--purple-dark)', marginBottom: '16px' }}>Bagaimana perasaanmu hari ini?</h2>
        <form onSubmit={handleSave} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <div style={{ display: 'flex', gap: '10px', fontSize: '32px' }}>
            {['😃', '😌', '😐', '😔', '😡'].map(e => (
              <span key={e} onClick={() => setEmoji(e)} style={{ cursor: 'pointer', opacity: emoji === e ? 1 : 0.4, transition: '0.2s', transform: emoji === e ? 'scale(1.2)' : 'none' }}>{e}</span>
            ))}
          </div>
          <textarea 
            placeholder="Ada cerita apa hari ini? (Opsional)" 
            value={note} 
            onChange={e => setNote(e.target.value)}
            style={{ padding: '12px', borderRadius: '12px', border: '1px solid var(--border-color)', outline: 'none', minHeight: '80px', fontFamily: 'inherit' }}
          />
          <button type="submit" className="btn-primary-pill" style={{ alignSelf: 'flex-end' }}>Simpan Mood</button>
        </form>
      </div>

      <div style={{ width: '100%', maxWidth: '600px' }}>
        <h3 style={{ marginBottom: '16px', color: 'var(--text-dark)' }}>Riwayat Perasaanmu</h3>
        {loading ? <p>Loading...</p> : moods.length === 0 ? <p style={{color:'var(--text-gray)'}}>Belum ada catatan.</p> : (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
            {moods.map((m, i) => (
              <div key={i} className="glass-card" style={{ padding: '16px', display: 'flex', gap: '16px', alignItems: 'center' }}>
                <span style={{ fontSize: '32px' }}>{m.emoji}</span>
                <div>
                  <div style={{ fontSize: '12px', color: 'var(--text-gray)' }}>{new Date(m.date).toLocaleString()}</div>
                  <div style={{ color: 'var(--text-dark)' }}>{m.note || <i>Tidak ada cerita.</i>}</div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

// ── PROFILE SCREEN ──────────────────────────────
function ProfileScreen({ currentUser, onLogout, onBack }) {
  return (
    <div className="landing-screen" style={{ justifyContent: 'center', alignItems: 'center' }}>
      <div className="glass-card" style={{ width: '400px', padding: '40px', textAlign: 'center' }}>
        <div style={{ width: '80px', height: '80px', borderRadius: '50%', background: 'var(--purple-main)', color: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '32px', margin: '0 auto 20px' }}>
          {currentUser[0].toUpperCase()}
        </div>
        <h2 style={{ fontFamily: "'Fraunces', serif", fontSize: '24px', color: 'var(--purple-dark)', marginBottom: '8px' }}>
          {currentUser}
        </h2>
        <p style={{ color: 'var(--text-gray)', marginBottom: '30px' }}>Member of PsycHelp</p>
        
        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          <button onClick={onBack} className="btn-secondary-pill" style={{ width: '100%' }}>Kembali ke Chat</button>
          <button onClick={onLogout} style={{ width: '100%', padding: '12px', borderRadius: '40px', background: '#FEE2E2', color: '#EF4444', border: 'none', cursor: 'pointer', fontWeight: 'bold' }}>Log Out</button>
        </div>
      </div>
    </div>
  );
}
"""

content = components + "\n" + content

# Handle views
views = """  if (appView === 'profile') {
    return <ProfileScreen currentUser={currentUser} onBack={() => setAppView('chat')} onLogout={() => { setCurrentUser(null); setAppView('landing'); }} />;
  }
  if (appView === 'mood') {
    return <MoodTrackerScreen currentUser={currentUser} onBack={() => setAppView('chat')} />;
  }"""
content = re.sub(
    r"  if \(appView === 'login'\) \{[\s\S]*?  \}",
    r"\g<0>\n" + views,
    content
)

# Header modification for chat
header_mod = """      <header className="chat-header">
        <div className="header-left">
          <button className="back-btn" onClick={() => setAppView('landing')}>
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none"><path d="M19 12H5M12 19l-7-7 7-7" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/></svg>
          </button>
          <div className="bot-info">
            <div className="bot-avatar">
              <img src="/yaya-avatar.png" alt="Yaya" onError={(e) => { e.target.style.display='none'; e.target.nextSibling.style.display='flex'; }} />
              <div style={{display:'none', width:'100%', height:'100%', alignItems:'center', justifyContent:'center', background:'var(--purple-main)', color:'white'}}>Y</div>
            </div>
            <div>
              <h2>Yaya</h2>
              <span className="status">AI Companion</span>
            </div>
          </div>
        </div>
        <div className="header-actions" style={{ display: 'flex', gap: '12px' }}>
          <button onClick={() => setAppView('mood')} className="btn-secondary-pill" style={{ padding: '8px 16px' }}>📊 Mood</button>
          <button onClick={() => setAppView('profile')} className="btn-primary-pill" style={{ padding: '8px 16px', background: 'var(--purple-dark)' }}>👤 Profil</button>
        </div>
      </header>"""
content = re.sub(
    r"      <header className=\"chat-header\">[\s\S]*?</header>",
    header_mod,
    content
)

# Add Voice Chat Logic
speech_state = """  const [isListening, setIsListening] = useState(false);
  const recognitionRef = React.useRef(null);

  React.useEffect(() => {
    if ('SpeechRecognition' in window || 'webkitSpeechRecognition' in window) {
      const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
      recognitionRef.current = new SpeechRecognition();
      recognitionRef.current.continuous = false;
      recognitionRef.current.lang = 'id-ID';
      
      recognitionRef.current.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        setInputText(prev => prev + ' ' + transcript);
      };
      
      recognitionRef.current.onend = () => {
        setIsListening(false);
      };
    }
  }, []);

  const toggleListening = () => {
    if (!recognitionRef.current) return alert('Browser kamu tidak mendukung fitur suara.');
    if (isListening) {
      recognitionRef.current.stop();
      setIsListening(false);
    } else {
      recognitionRef.current.start();
      setIsListening(true);
    }
  };"""

content = re.sub(
    r"  const \[currentUser, setCurrentUser\] = useState\(null\);",
    r"  const [currentUser, setCurrentUser] = useState(null);\n" + speech_state,
    content
)

# Add mic button to chat input
mic_btn = """        <div className="input-actions">
          <button onClick={toggleListening} style={{ background: 'none', border: 'none', fontSize: '20px', cursor: 'pointer', color: isListening ? 'red' : 'var(--text-gray)' }}>
            🎙️
          </button>
          <button className="send-btn" onClick={handleSend} disabled={!inputText.trim() || isLoading}>"""
content = re.sub(
    r"        <div className=\"input-actions\">\n          <button className=\"send-btn\" onClick=\{handleSend\} disabled=\{!inputText\.trim\(\) \|\| isLoading\}>",
    mic_btn,
    content
)

with open('src/App.jsx', 'w') as f:
    f.write(content)

print("Updated features in App.jsx")
