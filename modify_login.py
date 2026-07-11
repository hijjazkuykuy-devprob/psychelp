import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

new_login = """
// ── LOGIN / REGISTER SCREEN ──────────────────────────────
function LoginScreen({ onLoginSuccess, onBack }) {
  const [isRegister, setIsRegister] = useState(false);
  const [email, setEmail] = useState('');
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    
    const endpoint = isRegister ? '/api/register' : '/api/login';
    const payload = isRegister 
      ? { email, username, password } 
      : { identifier: username, password }; // 'username' state holds email/username during login

    try {
      const res = await fetch(`http://localhost:3001${endpoint}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      const data = await res.json();
      
      if (!res.ok) throw new Error(data.error);
      
      if (isRegister) {
        setIsRegister(false);
        setError('Registrasi berhasil! Silakan login menggunakan Email atau Username kamu.');
        setEmail('');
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

        {error && <div style={{ padding: '10px', background: error.includes('berhasil') ? '#D1FAE5' : '#FEE2E2', color: error.includes('berhasil') ? '#059669' : '#EF4444', borderRadius: '8px', fontSize: '13px', marginBottom: '16px' }}>{error}</div>}

        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          {isRegister && (
            <input 
              type="email" 
              placeholder="Alamat Email" 
              value={email} 
              onChange={e => setEmail(e.target.value)}
              style={{ padding: '12px 16px', borderRadius: '12px', border: '1px solid var(--border-color)', outline: 'none' }}
              required 
            />
          )}
          <input 
            type="text" 
            placeholder={isRegister ? "Username" : "Email atau Username"} 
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

content = re.sub(
    r"// ── LOGIN / REGISTER SCREEN ──────────────────────────────[\s\S]*?    </div>\n  \);\n}",
    new_login.strip(),
    content
)

with open('src/App.jsx', 'w') as f:
    f.write(content)

print("App.jsx updated with email login")
