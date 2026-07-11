import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

new_sections = """
      {/* ── ABOUT SECTION ── */}
      <div id="about" className="health-tips-section">
        <h2 className="section-heading">{t.sections?.about.title || 'Tentang Kami'}</h2>
        <div className="tips-grid" style={{ maxWidth: '800px' }}>
          <div className="tip-card" style={{ padding: '40px' }}>
            <p style={{ fontSize: '18px', lineHeight: '1.6', color: 'var(--text-gray)' }}>
              {t.sections?.about.desc || 'Deskripsi Tentang Kami'}
            </p>
          </div>
        </div>
      </div>

      {/* ── HOW IT WORKS SECTION ── */}
      <div id="howItWorks" className="health-tips-section">
        <h2 className="section-heading">{t.sections?.howItWorks.title || 'Cara Kerja'}</h2>
        <div className="tips-grid">
          <div className="tip-card">
            <span className="tip-icon">📝</span>
            <h3>{t.sections?.howItWorks.step1 || 'Step 1'}</h3>
            <p>{t.sections?.howItWorks.step1Desc || 'Desc 1'}</p>
          </div>
          <div className="tip-card">
            <span className="tip-icon">💬</span>
            <h3>{t.sections?.howItWorks.step2 || 'Step 2'}</h3>
            <p>{t.sections?.howItWorks.step2Desc || 'Desc 2'}</p>
          </div>
          <div className="tip-card">
            <span className="tip-icon">🌱</span>
            <h3>{t.sections?.howItWorks.step3 || 'Step 3'}</h3>
            <p>{t.sections?.howItWorks.step3Desc || 'Desc 3'}</p>
          </div>
        </div>
      </div>

      {/* ── TEAM SECTION ── */}
      <div id="team" className="health-tips-section">
        <h2 className="section-heading">{t.sections?.team.title || 'Tim Kami'}</h2>
        <div className="tips-grid" style={{ maxWidth: '800px' }}>
          <div className="tip-card" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
            <div style={{ width: '80px', height: '80px', borderRadius: '50%', background: 'var(--purple-main)', color: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '32px', marginBottom: '16px' }}>Y</div>
            <h3>{t.sections?.team.member1 || 'Member 1'}</h3>
            <p>{t.sections?.team.role1 || 'Role 1'}</p>
          </div>
          <div className="tip-card" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
            <div style={{ width: '80px', height: '80px', borderRadius: '50%', background: 'var(--purple-light)', color: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '32px', marginBottom: '16px' }}>A</div>
            <h3>{t.sections?.team.member2 || 'Member 2'}</h3>
            <p>{t.sections?.team.role2 || 'Role 2'}</p>
          </div>
        </div>
      </div>

      {/* ── BLOG SECTION ── */}
      <div id="blog" className="health-tips-section">
        <h2 className="section-heading">{t.sections?.blog.title || 'Blog'}</h2>
        <div className="tips-grid" style={{ maxWidth: '800px' }}>
          <div className="tip-card" style={{ textAlign: 'left', display: 'flex', gap: '16px' }}>
            <div style={{ width: '100px', height: '100px', background: 'var(--border-color)', borderRadius: '12px' }}></div>
            <div style={{ flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
              <h3 style={{ fontSize: '18px', marginBottom: '8px' }}>{t.sections?.blog.article1 || 'Article 1'}</h3>
              <a href="#" style={{ color: 'var(--purple-main)', textDecoration: 'none', fontWeight: 'bold' }}>Baca selengkapnya →</a>
            </div>
          </div>
          <div className="tip-card" style={{ textAlign: 'left', display: 'flex', gap: '16px' }}>
            <div style={{ width: '100px', height: '100px', background: 'var(--border-color)', borderRadius: '12px' }}></div>
            <div style={{ flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
              <h3 style={{ fontSize: '18px', marginBottom: '8px' }}>{t.sections?.blog.article2 || 'Article 2'}</h3>
              <a href="#" style={{ color: 'var(--purple-main)', textDecoration: 'none', fontWeight: 'bold' }}>Baca selengkapnya →</a>
            </div>
          </div>
        </div>
      </div>
"""

# Replace the closing tags of LandingScreen
content = content.replace(
    "        </div>\n      </div>\n    </div>\n  );\n}\n\n// ── QUIZ SCREEN ──────────────────────────────────────────",
    "        </div>\n      </div>\n" + new_sections + "    </div>\n  );\n}\n\n// ── QUIZ SCREEN ──────────────────────────────────────────"
)

# Fix the navigation links
nav_links_target = """        <ul className="nav-links">
          <li><a href="#" onClick={(e) => { e.preventDefault(); alert('Fitur "Tentang Kami" akan segera hadir! 🚀'); }}>{t.nav.about}</a></li>
          <li><a href="#" onClick={(e) => { e.preventDefault(); alert('Fitur "Cara Kerja" akan segera hadir! 🚀'); }}>{t.nav.howItWorks}</a></li>
          <li><a href="#" onClick={(e) => { e.preventDefault(); document.querySelector('.health-tips-section')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.whyPsycHelp}</a></li>
          <li><a href="#" onClick={(e) => { e.preventDefault(); alert('Fitur "Tim Kami" akan segera hadir! 🚀'); }}>{t.nav.team}</a></li>
          <li><a href="#" onClick={(e) => { e.preventDefault(); alert('Fitur "Blog" akan segera hadir! 🚀'); }}>{t.nav.blog}</a></li>
        </ul>"""

nav_links_replacement = """        <ul className="nav-links">
          <li><a href="#about" onClick={(e) => { e.preventDefault(); document.getElementById('about')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.about}</a></li>
          <li><a href="#howItWorks" onClick={(e) => { e.preventDefault(); document.getElementById('howItWorks')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.howItWorks}</a></li>
          <li><a href="#whyPsycHelp" onClick={(e) => { e.preventDefault(); document.querySelector('.health-tips-section')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.whyPsycHelp}</a></li>
          <li><a href="#team" onClick={(e) => { e.preventDefault(); document.getElementById('team')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.team}</a></li>
          <li><a href="#blog" onClick={(e) => { e.preventDefault(); document.getElementById('blog')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.blog}</a></li>
        </ul>"""

content = content.replace(nav_links_target, nav_links_replacement)

# Also ensure the first health tips section has id="whyPsycHelp"
content = content.replace('<div className="health-tips-section">\n        <h2 className="section-heading">{t.healthTips.heading}</h2>', '<div id="whyPsycHelp" className="health-tips-section">\n        <h2 className="section-heading">{t.healthTips.heading}</h2>', 1)

with open('src/App.jsx', 'w') as f:
    f.write(content)
