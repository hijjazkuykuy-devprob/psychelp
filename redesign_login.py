import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

old_login_screen = """  return (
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
            placeholder={t.auth.password} 
            value={password} 
            onChange={e => setPassword(e.target.value)}
            style={{ padding: '12px 16px', borderRadius: '12px', border: '1px solid var(--border-color)', outline: 'none' }}
            required 
          />
          <button type="submit" className="btn-primary-pill" style={{ width: '100%', marginTop: '8px' }}>
            {isRegister ? 'Daftar' : 'Login'}
          </button>
        </form>

        <p style={{ textAlign: 'center', marginTop: '24px', fontSize: '14px', color: 'var(--text-gray)' }}>
          {isRegister ? 'Sudah punya akun? ' : 'Belum punya akun? '}
          <button onClick={() => { setIsRegister(!isRegister); setError(''); }} style={{ background: 'none', border: 'none', color: 'var(--purple-main)', fontWeight: 'bold', cursor: 'pointer' }}>
            {isRegister ? 'Login di sini' : 'Daftar sekarang'}
          </button>
        </p>
      </div>
    </div>
  );
"""

new_login_screen = """  return (
    <div className="landing-screen" style={{ justifyContent: 'center', alignItems: 'center', position: 'relative', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', width: '600px', height: '600px', background: 'radial-gradient(circle, var(--purple-light) 0%, transparent 70%)', top: '-20%', left: '-10%', zIndex: 1, opacity: 0.8 }}></div>
      <div style={{ position: 'absolute', width: '500px', height: '500px', background: 'radial-gradient(circle, var(--pink-light) 0%, transparent 70%)', bottom: '-20%', right: '-10%', zIndex: 1, opacity: 0.8 }}></div>
      
      <div className="glass-card" style={{ width: '450px', padding: '48px', zIndex: 2, background: 'rgba(255, 255, 255, 0.75)', backdropFilter: 'blur(30px)', border: '1px solid rgba(255, 255, 255, 0.8)', borderRadius: '32px', boxShadow: '0 30px 60px rgba(0,0,0,0.08)' }}>
        <button onClick={onBack} style={{ background: 'none', border: 'none', color: 'var(--text-gray)', fontSize: '14px', marginBottom: '32px', cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px', transition: 'all 0.2s' }} onMouseEnter={e => e.currentTarget.style.color = 'var(--purple-main)'} onMouseLeave={e => e.currentTarget.style.color = 'var(--text-gray)'}>
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>
          Kembali
        </button>
        
        <h2 style={{ fontFamily: "'Plus Jakarta Sans', sans-serif", fontSize: '32px', fontWeight: '800', color: 'var(--text-dark)', marginBottom: '8px', letterSpacing: '-1px' }}>
          {isRegister ? 'Buat Akun ✨' : 'Selamat Datang! 👋'}
        </h2>
        <p style={{ color: 'var(--text-gray)', marginBottom: '32px', fontSize: '15px', lineHeight: '1.5' }}>
          {isRegister ? 'Mulai perjalanan sehat mentalmu bersama Yaya.' : 'Masuk untuk melanjutkan obrolanmu dengan Yaya.'}
        </p>

        {error && <div style={{ padding: '12px 16px', background: error.includes('berhasil') ? 'rgba(5, 150, 105, 0.1)' : 'rgba(239, 68, 68, 0.1)', color: error.includes('berhasil') ? '#059669' : '#EF4444', borderRadius: '12px', fontSize: '14px', marginBottom: '24px', border: error.includes('berhasil') ? '1px solid rgba(5, 150, 105, 0.2)' : '1px solid rgba(239, 68, 68, 0.2)' }}>{error}</div>}

        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
          {isRegister && (
            <input 
              type="email" 
              placeholder="Alamat Email" 
              value={email} 
              onChange={e => setEmail(e.target.value)}
              style={{ padding: '16px 20px', borderRadius: '16px', border: '1px solid rgba(0,0,0,0.1)', outline: 'none', background: 'rgba(255,255,255,0.8)', fontSize: '15px', transition: 'all 0.2s' }}
              onFocus={e => e.currentTarget.style.border = '1px solid var(--purple-main)'}
              onBlur={e => e.currentTarget.style.border = '1px solid rgba(0,0,0,0.1)'}
              required 
            />
          )}
          <input 
            type="text" 
            placeholder={isRegister ? "Username" : "Email atau Username"} 
            value={username} 
            onChange={e => setUsername(e.target.value)}
            style={{ padding: '16px 20px', borderRadius: '16px', border: '1px solid rgba(0,0,0,0.1)', outline: 'none', background: 'rgba(255,255,255,0.8)', fontSize: '15px', transition: 'all 0.2s' }}
            onFocus={e => e.currentTarget.style.border = '1px solid var(--purple-main)'}
            onBlur={e => e.currentTarget.style.border = '1px solid rgba(0,0,0,0.1)'}
            required 
          />
          <input 
            type="password" 
            placeholder={t.auth.password} 
            value={password} 
            onChange={e => setPassword(e.target.value)}
            style={{ padding: '16px 20px', borderRadius: '16px', border: '1px solid rgba(0,0,0,0.1)', outline: 'none', background: 'rgba(255,255,255,0.8)', fontSize: '15px', transition: 'all 0.2s' }}
            onFocus={e => e.currentTarget.style.border = '1px solid var(--purple-main)'}
            onBlur={e => e.currentTarget.style.border = '1px solid rgba(0,0,0,0.1)'}
            required 
          />
          <button type="submit" style={{ width: '100%', marginTop: '12px', padding: '16px', borderRadius: '16px', background: 'var(--purple-main)', color: 'white', fontWeight: 'bold', fontSize: '16px', border: 'none', cursor: 'pointer', transition: 'all 0.2s', boxShadow: '0 10px 20px rgba(132, 114, 179, 0.3)' }} onMouseEnter={e => { e.currentTarget.style.transform = 'translateY(-2px)'; e.currentTarget.style.boxShadow = '0 15px 25px rgba(132, 114, 179, 0.4)'; }} onMouseLeave={e => { e.currentTarget.style.transform = 'none'; e.currentTarget.style.boxShadow = '0 10px 20px rgba(132, 114, 179, 0.3)'; }}>
            {isRegister ? 'Daftar Sekarang' : 'Masuk Sekarang'}
          </button>
        </form>

        <p style={{ textAlign: 'center', marginTop: '32px', fontSize: '15px', color: 'var(--text-gray)' }}>
          {isRegister ? 'Sudah punya akun? ' : 'Belum punya akun? '}
          <button onClick={() => { setIsRegister(!isRegister); setError(''); }} style={{ background: 'none', border: 'none', color: 'var(--purple-main)', fontWeight: 'bold', cursor: 'pointer', fontSize: '15px' }} onMouseEnter={e => e.currentTarget.style.textDecoration = 'underline'} onMouseLeave={e => e.currentTarget.style.textDecoration = 'none'}>
            {isRegister ? 'Login di sini' : 'Daftar sekarang'}
          </button>
        </p>
      </div>
    </div>
  );
"""

content = content.replace(old_login_screen, new_login_screen)

with open('src/App.jsx', 'w') as f:
    f.write(content)

