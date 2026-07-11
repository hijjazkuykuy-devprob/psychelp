import re

# Patch App.jsx
with open('src/App.jsx', 'r') as f:
    app_content = f.read()

left_widgets = """          <div className="hero-cta">
            <button className="btn-text-icon" onClick={onStartQuiz}>
              {t.hero.btnQuiz} <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><circle cx="12" cy="12" r="10"/><path d="M12 16l4-4-4-4M8 12h8"/></svg>
            </button>
            <button className="btn-primary-pill" onClick={onStartChat}>{t.nav.chatYaya}</button>
          </div>

          <div className="hero-widgets" style={{ marginTop: '40px' }}>
            <div className="mood-widget glass-card" style={{ padding: '16px 24px', display: 'inline-flex', alignItems: 'center', gap: '16px', marginBottom: '20px', borderRadius: '100px' }}>
              <span className="mood-title" style={{ fontSize: '14px', fontWeight: 'bold', color: 'var(--text-dark)' }}>{t.widgets?.moodTitle || 'Cek Mood:'}</span>
              <div className="mood-emojis" style={{ display: 'flex', gap: '12px', fontSize: '24px' }}>
                <span style={{ cursor: 'pointer', transition: 'transform 0.2s' }} onMouseEnter={e => e.target.style.transform = 'scale(1.2)'} onMouseLeave={e => e.target.style.transform = 'scale(1)'} onClick={() => alert('Tetap semangat! Yaya ada di sini untukmu.')}>😭</span>
                <span style={{ cursor: 'pointer', transition: 'transform 0.2s' }} onMouseEnter={e => e.target.style.transform = 'scale(1.2)'} onMouseLeave={e => e.target.style.transform = 'scale(1)'} onClick={() => alert('Sedang bersedih? Yuk cerita ke Yaya.')}>😔</span>
                <span style={{ cursor: 'pointer', transition: 'transform 0.2s' }} onMouseEnter={e => e.target.style.transform = 'scale(1.2)'} onMouseLeave={e => e.target.style.transform = 'scale(1)'} onClick={() => alert('Semoga harimu lebih baik dari sekarang!')}>😐</span>
                <span style={{ cursor: 'pointer', transition: 'transform 0.2s' }} onMouseEnter={e => e.target.style.transform = 'scale(1.2)'} onMouseLeave={e => e.target.style.transform = 'scale(1)'} onClick={() => alert('Wah, syukurlah harimu menyenangkan!')}>🙂</span>
                <span style={{ cursor: 'pointer', transition: 'transform 0.2s' }} onMouseEnter={e => e.target.style.transform = 'scale(1.2)'} onMouseLeave={e => e.target.style.transform = 'scale(1)'} onClick={() => alert('Luar biasa! Terus tebarkan aura positifmu!')}>🤩</span>
              </div>
            </div>
            <div className="stats-row" style={{ display: 'flex', gap: '16px', flexWrap: 'wrap' }}>
              {t.widgets?.stats?.map((s, i) => <span key={i} className="stat-badge" style={{ fontSize: '12px', background: 'rgba(255,255,255,0.4)', padding: '6px 12px', borderRadius: '16px', color: 'var(--text-gray)', fontWeight: '500' }}>{s}</span>) || null}
            </div>
          </div>"""

right_widgets = """        <div className="hero-visuals" style={{ position: 'relative', height: '100%', minHeight: '500px' }}>
          <div className="quote-card glass-card" style={{ position: 'absolute', top: '10%', right: '5%', width: '300px', padding: '24px', borderRadius: '24px', zIndex: 3, boxShadow: '0 20px 40px rgba(0,0,0,0.1)' }}>
            <p className="quote-text" style={{ fontStyle: 'italic', fontSize: '16px', color: 'var(--text-dark)', marginBottom: '12px', lineHeight: '1.5' }}>"{t.widgets?.quote || 'Langkah kecil membuat perbedaan.'}"</p>
            <p className="quote-author" style={{ fontSize: '14px', fontWeight: 'bold', color: 'var(--purple-main)', textAlign: 'right' }}>{t.widgets?.quoteAuthor || '— PsycHelp'}</p>
          </div>
          
          <div className="floating-cards-container" style={{ position: 'absolute', bottom: '15%', left: '10%', zIndex: 2 }}>
            <div className="float-card fc-1 glass-card" style={{ position: 'absolute', top: '0', left: '0', padding: '16px 24px', borderRadius: '100px', display: 'flex', alignItems: 'center', gap: '12px', transform: 'rotate(-5deg)', boxShadow: '0 10px 30px rgba(0,0,0,0.05)', whiteSpace: 'nowrap', fontWeight: 'bold', color: 'var(--text-dark)' }}>
              <span style={{ fontSize: '24px', background: 'var(--bg-main)', borderRadius: '50%', width: '40px', height: '40px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>🤖</span>
              {t.widgets?.card1 || 'Konseling AI'}
            </div>
            <div className="float-card fc-2 glass-card" style={{ position: 'absolute', top: '70px', left: '40px', padding: '16px 24px', borderRadius: '100px', display: 'flex', alignItems: 'center', gap: '12px', transform: 'rotate(3deg)', boxShadow: '0 10px 30px rgba(0,0,0,0.05)', whiteSpace: 'nowrap', fontWeight: 'bold', color: 'var(--text-dark)' }}>
              <span style={{ fontSize: '24px', background: 'var(--bg-main)', borderRadius: '50%', width: '40px', height: '40px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>📓</span>
              {t.widgets?.card2 || 'Jurnal Harian'}
            </div>
            <div className="float-card fc-3 glass-card" style={{ position: 'absolute', top: '140px', left: '10px', padding: '16px 24px', borderRadius: '100px', display: 'flex', alignItems: 'center', gap: '12px', transform: 'rotate(-2deg)', boxShadow: '0 10px 30px rgba(0,0,0,0.05)', whiteSpace: 'nowrap', fontWeight: 'bold', color: 'var(--text-dark)' }}>
              <span style={{ fontSize: '24px', background: 'var(--bg-main)', borderRadius: '50%', width: '40px', height: '40px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>🍃</span>
              {t.widgets?.card3 || 'Relaksasi'}
            </div>
          </div>
        </div>"""


old_cta = """          <div className="hero-cta">
            <button className="btn-text-icon" onClick={onStartQuiz}>
              {t.hero.btnQuiz} <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><circle cx="12" cy="12" r="10"/><path d="M12 16l4-4-4-4M8 12h8"/></svg>
            </button>
            <button className="btn-primary-pill" onClick={onStartChat}>{t.nav.chatYaya}</button>
          </div>"""

app_content = app_content.replace(old_cta, left_widgets)
app_content = app_content.replace('<div className="hero-visuals">\n        </div>', right_widgets)

with open('src/App.jsx', 'w') as f:
    f.write(app_content)
