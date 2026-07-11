import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

login_component = """
// ── LOGIN / REGISTER SCREEN ──────────────────────────────
function LoginScreen({ onLoginSuccess, onBack }) {
  const [isRegister, setIsRegister] = useState(false);
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    
    const endpoint = isRegister ? '/api/register' : '/api/login';
    try {
      const res = await fetch(`http://localhost:3001${endpoint}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, password })
      });
      const data = await res.json();
      
      if (!res.ok) throw new Error(data.error);
      
      if (isRegister) {
        setIsRegister(false);
        setError('Registrasi berhasil! Silakan login.');
      } else {
        onLoginSuccess(data.username);
      }
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="landing-screen" style={{ justifyContent: 'center', alignItems: 'center' }}>
      <div className="glass-card" style={{ width: '400px', padding: '40px' }}>
        <button onClick={onBack} style={{ background: 'none', border: 'none', color: 'var(--text-gray)', fontSize: '14px', marginBottom: '20px', cursor: 'pointer' }}>← Kembali</button>
        <h2 style={{ fontFamily: "'Fraunces', serif", fontSize: '28px', color: 'var(--purple-dark)', marginBottom: '8px' }}>
          {isRegister ? 'Daftar Akun Baru' : 'Selamat Datang!'}
        </h2>
        <p style={{ color: 'var(--text-gray)', marginBottom: '24px', fontSize: '14px' }}>
          {isRegister ? 'Mulai perjalanan sehat mentalmu.' : 'Masuk untuk melanjutkan obrolanmu dengan Yaya.'}
        </p>

        {error && <div style={{ padding: '10px', background: '#FEE2E2', color: '#EF4444', borderRadius: '8px', fontSize: '13px', marginBottom: '16px' }}>{error}</div>}

        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <input 
            type="text" 
            placeholder="Username" 
            value={username} 
            onChange={e => setUsername(e.target.value)}
            style={{ padding: '12px 16px', borderRadius: '12px', border: '1px solid var(--border-color)', outline: 'none' }}
            required 
          />
          <input 
            type="password" 
            placeholder="Password" 
            value={password} 
            onChange={e => setPassword(e.target.value)}
            style={{ padding: '12px 16px', borderRadius: '12px', border: '1px solid var(--border-color)', outline: 'none' }}
            required 
          />
          <button type="submit" className="btn-primary-pill" style={{ width: '100%', marginTop: '8px' }}>
            {isRegister ? 'Daftar' : 'Login'}
          </button>
        </form>

        <p style={{ textAlign: 'center', marginTop: '24px', fontSize: '13px', color: 'var(--text-gray)' }}>
          {isRegister ? 'Sudah punya akun? ' : 'Belum punya akun? '}
          <span onClick={() => setIsRegister(!isRegister)} style={{ color: 'var(--purple-main)', cursor: 'pointer', fontWeight: 'bold' }}>
            {isRegister ? 'Login di sini' : 'Daftar sekarang'}
          </span>
        </p>
      </div>
    </div>
  );
}
"""

content = content.replace('// ── LANDING SCREEN ─────────────────────────────────────────', login_component + '\n// ── LANDING SCREEN ─────────────────────────────────────────')

# Modify App State and handleDirectChat
state_additions = """  const [appView, setAppView] = useState('landing');
  const [currentUser, setCurrentUser] = useState(null);"""
content = content.replace("const [appView, setAppView] = useState('landing');", state_additions)

handle_chat_mod = """
  const handleDirectChat = async () => {
    if (!currentUser) {
      setAppView('login');
      return;
    }
    setAppView('chat');
    setQuizResult(null); 
    
    // Fetch History
    try {
      const res = await fetch(`http://localhost:3001/api/messages/${currentUser}`);
      const history = await res.json();
      if (history && history.length > 0) {
         setMessages(history);
         const loadedChat = await initChat(history);
         setChat(loadedChat);
         return; // history loaded
      }
    } catch(e) {}

    const newChat = await initChat();
    setChat(newChat);
    if (newChat) {
      const starterText = "Halo Yaya! Gue pengen ngobrol santai aja nih.";
      const starterMsg = { username: currentUser, role: 'user', text: starterText, time: getTime() };
      setMessages([{ id: Date.now(), ...starterMsg }]);
      
      // Save to DB
      fetch('http://localhost:3001/api/messages', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(starterMsg) });

      setIsLoading(true);
      setStreamingText('');
      try {
        const res = await newChat.sendMessageStream(starterText);
        let fullText = '';
        setIsLoading(false);
        for await (const chunk of res.stream) { fullText += chunk.text(); setStreamingText(fullText); }
        
        const aiMsg = { username: currentUser, role: 'ai', text: fullText, time: getTime() };
        setMessages(prev => [...prev, { id: Date.now() + 1, ...aiMsg }]);
        fetch('http://localhost:3001/api/messages', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(aiMsg) });
        
        setStreamingText('');
        setShowQuickReplies(true);
      } catch (err) {
        setIsLoading(false);
        setStreamingText('');
        const fallbackMsg = { username: currentUser, role: 'ai', text: 'Halo! Ada yang pengen diceritain? Gue dengerin.', time: getTime() };
        setMessages(prev => [...prev, { id: Date.now() + 1, ...fallbackMsg }]);
        fetch('http://localhost:3001/api/messages', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(fallbackMsg) });
      }
    }
  };
"""

# We replace the handleDirectChat definition
content = re.sub(r'  const handleDirectChat = async \(\) => \{[\s\S]*?    \} catch \(err\) \{[\s\S]*?    \}\n  \};', handle_chat_mod, content)

# Modify handleSend logic to also save user and ai message to backend
handle_send_mod = """
  const handleSend = async () => {
    if (!inputText.trim() || !chat || isLoading) return;
    
    const userMsg = { username: currentUser, role: 'user', text: inputText, time: getTime() };
    setMessages(prev => [...prev, { id: Date.now(), ...userMsg }]);
    fetch('http://localhost:3001/api/messages', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(userMsg) });

    setInputText('');
    setShowQuickReplies(false);
    setIsLoading(true);

    try {
      const result = await chat.sendMessageStream(userMsg.text);
      let aiText = '';
      setIsLoading(false);
      for await (const chunk of result.stream) {
        aiText += chunk.text();
        setStreamingText(aiText);
      }
      
      const aiMsg = { username: currentUser, role: 'ai', text: aiText, time: getTime() };
      setMessages(prev => [...prev, { id: Date.now() + 1, ...aiMsg }]);
      fetch('http://localhost:3001/api/messages', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(aiMsg) });
      
      setStreamingText('');
    } catch (error) {
      console.error('Error sending message:', error);
      setIsLoading(false);
      setStreamingText('');
      
      const errMsg = { username: currentUser, role: 'ai', text: 'Maaf, Yaya lagi agak pusing nih mikirin koneksi. Coba lagi bentar ya.', time: getTime() };
      setMessages(prev => [...prev, { id: Date.now() + 1, ...errMsg }]);
      fetch('http://localhost:3001/api/messages', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(errMsg) });
    }
  };
"""
content = re.sub(r'  const handleSend = async \(\) => \{[\s\S]*?    \} catch \(error\) \{[\s\S]*?    \}\n  \};', handle_send_mod, content)

# Inject login view rendering
login_view = """
  if (appView === 'login') {
    return <LoginScreen onLoginSuccess={(u) => { setCurrentUser(u); handleDirectChat(); }} onBack={() => setAppView('landing')} />;
  }
"""
content = content.replace("if (appView === 'landing') {", login_view + "\n  if (appView === 'landing') {")

# To fix initChat logic to handle history mapping, but actually the history from DB is `{ role: 'user' | 'ai', text: '...' }` which maps perfectly.
# Wait, Gemini uses `role: 'model'` instead of `'ai'` in its history. I should fix initChat.
init_chat_fix = """
async function initChat(dbHistory = []) {
  try {
    const geminiHistory = dbHistory.map(msg => ({
      role: msg.role === 'ai' ? 'model' : 'user',
      parts: [{ text: msg.text }]
    }));
    
    const chat = model.startChat({
      history: geminiHistory,
      generationConfig: { maxOutputTokens: 200, temperature: 0.9 },
    });
    return chat;
  } catch (error) {
    console.error('Error initializing chat:', error);
    return null;
  }
}
"""
content = re.sub(r'async function initChat\(\) \{[\s\S]*?  \}\n\}', init_chat_fix, content)

with open('src/App.jsx', 'w') as f:
    f.write(content)

print("Done updating App.jsx")
