import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

# 1. Add currentTab state
content = content.replace(
    "function LandingScreen({ onStartQuiz, onStartChat, onLoginClick }) {\n  const { language, setLanguage, t } = useContext(LanguageContext);\n  const toggleLang = () => setLanguage(language === 'ID' ? 'EN' : 'ID');",
    "function LandingScreen({ onStartQuiz, onStartChat, onLoginClick }) {\n  const { language, setLanguage, t } = useContext(LanguageContext);\n  const toggleLang = () => setLanguage(language === 'ID' ? 'EN' : 'ID');\n  const [currentTab, setCurrentTab] = useState('home');"
)

# 2. Fix the logo click
content = content.replace(
    '<div className="nav-logo">',
    '<div className="nav-logo" onClick={() => setCurrentTab(\'home\')} style={{cursor: \'pointer\'}}>'
)

# 3. Update the nav links
old_nav_links = """        <ul className="nav-links">
          <li><a href="#about" onClick={(e) => { e.preventDefault(); document.getElementById('about')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.about}</a></li>
          <li><a href="#howItWorks" onClick={(e) => { e.preventDefault(); document.getElementById('howItWorks')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.howItWorks}</a></li>
          <li><a href="#whyPsycHelp" onClick={(e) => { e.preventDefault(); document.querySelector('.health-tips-section')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.whyPsycHelp}</a></li>
          <li><a href="#team" onClick={(e) => { e.preventDefault(); document.getElementById('team')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.team}</a></li>
          <li><a href="#blog" onClick={(e) => { e.preventDefault(); document.getElementById('blog')?.scrollIntoView({ behavior: 'smooth' }); }}>{t.nav.blog}</a></li>
        </ul>"""

new_nav_links = """        <ul className="nav-links">
          <li><a href="#about" onClick={(e) => { e.preventDefault(); setCurrentTab('about'); }}>{t.nav.about}</a></li>
          <li><a href="#howItWorks" onClick={(e) => { e.preventDefault(); setCurrentTab('howItWorks'); }}>{t.nav.howItWorks}</a></li>
          <li><a href="#whyPsycHelp" onClick={(e) => { e.preventDefault(); setCurrentTab('healthTips'); }}>{t.nav.whyPsycHelp}</a></li>
          <li><a href="#team" onClick={(e) => { e.preventDefault(); setCurrentTab('team'); }}>{t.nav.team}</a></li>
          <li><a href="#blog" onClick={(e) => { e.preventDefault(); setCurrentTab('blog'); }}>{t.nav.blog}</a></li>
        </ul>"""

content = content.replace(old_nav_links, new_nav_links)

# 4. Wrap sections
content = content.replace('<div className="landing-main">', "{currentTab === 'home' && (\n      <div className=\"landing-main\">")
content = content.replace('</div>\n\n      {/* Removed landing-cards per request */}', '</div>\n      )}\n\n      {/* Removed landing-cards per request */}')

content = content.replace('<div id="whyPsycHelp" className="health-tips-section">', "{currentTab === 'healthTips' && (\n      <div id=\"whyPsycHelp\" className=\"health-tips-section\">")
content = content.replace('</div>\n\n      {/* ── ABOUT SECTION ── */}', '</div>\n      )}\n\n      {/* ── ABOUT SECTION ── */}')

content = content.replace('<div id="about" className="health-tips-section">', "{currentTab === 'about' && (\n      <div id=\"about\" className=\"health-tips-section\">")
content = content.replace('</div>\n\n      {/* ── HOW IT WORKS SECTION ── */}', '</div>\n      )}\n\n      {/* ── HOW IT WORKS SECTION ── */}')

content = content.replace('<div id="howItWorks" className="health-tips-section">', "{currentTab === 'howItWorks' && (\n      <div id=\"howItWorks\" className=\"health-tips-section\">")
content = content.replace('</div>\n\n      {/* ── TEAM SECTION ── */}', '</div>\n      )}\n\n      {/* ── TEAM SECTION ── */}')

content = content.replace('<div id="team" className="health-tips-section">', "{currentTab === 'team' && (\n      <div id=\"team\" className=\"health-tips-section\">")
content = content.replace('</div>\n\n      {/* ── BLOG SECTION ── */}', '</div>\n      )}\n\n      {/* ── BLOG SECTION ── */}')

content = content.replace('<div id="blog" className="health-tips-section">', "{currentTab === 'blog' && (\n      <div id=\"blog\" className=\"health-tips-section\">")

# The end of LandingScreen has </div>\n    </div>\n  );\n}
# We need to close the blog wrap right before the final </div> of landing-screen
content = content.replace('      </div>\n    </div>\n  );\n}\n\n// ── QUIZ SCREEN ──────────────────────────────────────────', '      </div>\n      )}\n    </div>\n  );\n}\n\n// ── QUIZ SCREEN ──────────────────────────────────────────')


with open('src/App.jsx', 'w') as f:
    f.write(content)
