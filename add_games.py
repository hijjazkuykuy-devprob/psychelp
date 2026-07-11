import re

def patch_app_jsx():
    with open('src/App.jsx', 'r') as f:
        content = f.read()

    # 1. Randomize Options
    randomize_code = """
        const shuffled = [...QUIZ_POOL].sort(() => 0.5 - Math.random());
        const shuffledWithOpts = shuffled.map(q => ({
          ...q,
          options: [...q.options].sort(() => 0.5 - Math.random())
        }));
        setQuestions(shuffledWithOpts.slice(0, 10));
"""
    content = re.sub(
        r'const shuffled = \[\.\.\.QUIZ_POOL\]\.sort\(\(\) => 0\.5 - Math\.random\(\)\);\s*setQuestions\(shuffled\.slice\(0, 10\)\);',
        randomize_code,
        content
    )

    # 2. Add GamesScreen Component
    games_screen_code = """
// ── GAMES SCREEN ─────────────────────────────────────────
function GamesScreen({ onBack }) {
  const [activeGame, setActiveGame] = useState(null);
  const [breathPhase, setBreathPhase] = useState('in'); // 'in', 'hold', 'out'

  useEffect(() => {
    if (activeGame === 'breath') {
      const interval = setInterval(() => {
        setBreathPhase(p => p === 'in' ? 'hold' : p === 'hold' ? 'out' : 'in');
      }, 4000);
      return () => clearInterval(interval);
    }
  }, [activeGame]);

  if (activeGame === 'breath') {
    return (
      <div className="quiz-fullscreen" style={{ flexDirection: 'column', background: '#0F172A', color: 'white' }}>
        <button className="qfs-close-btn" onClick={() => setActiveGame(null)} style={{ color: 'white' }}>✕</button>
        <h2 style={{ marginBottom: '80px', fontFamily: "'Fraunces', serif" }}>Breathing Sync</h2>
        <div className={`breath-circle ${breathPhase}`}>
          {breathPhase === 'in' ? 'Tarik Napas...' : breathPhase === 'hold' ? 'Tahan...' : 'Hembuskan...'}
        </div>
      </div>
    );
  }

  return (
    <div className="landing-screen" style={{ background: 'var(--bg-main)', minHeight: '100vh' }}>
      <nav className="landing-nav">
        <div className="nav-logo" onClick={onBack} style={{cursor: 'pointer'}}>
          <img src="/logo.png" alt="PsycHelp Logo" />
          <span>Kembali</span>
        </div>
      </nav>
      <div className="landing-main" style={{ paddingTop: '100px' }}>
        <h1 className="hero-title" style={{ textAlign: 'center' }}>Pusat Relaksasi</h1>
        <p className="hero-subtitle" style={{ textAlign: 'center', marginBottom: '60px' }}>Pilih mini-game untuk menenangkan pikiranmu sejenak.</p>
        
        <div className="tips-grid" style={{ maxWidth: '1000px', margin: '0 auto' }}>
          <div className="tip-card" onClick={() => setActiveGame('breath')} style={{ cursor: 'pointer', textAlign: 'center', padding: '40px' }}>
            <span style={{ fontSize: '64px', display: 'block', marginBottom: '16px' }}>🌬️</span>
            <h3>Breathing Sync</h3>
            <p>Latihan pernapasan 4-7-8 untuk menurunkan detak jantung secara instan.</p>
            <button className="btn-primary-pill" style={{ marginTop: '20px' }}>Mainkan</button>
          </div>
          <div className="tip-card" onClick={() => alert('Game Kabut Pikiran akan segera hadir!')} style={{ cursor: 'pointer', textAlign: 'center', padding: '40px', opacity: 0.7 }}>
            <span style={{ fontSize: '64px', display: 'block', marginBottom: '16px' }}>🌫️</span>
            <h3>Clear the Fog</h3>
            <p>Usap layar untuk menghapus kabut pikiran (Segera Hadir).</p>
            <button className="btn-secondary-pill" style={{ marginTop: '20px' }}>Segera</button>
          </div>
        </div>
      </div>
    </div>
  );
}

"""
    if "function GamesScreen" not in content:
        content = content.replace("// ── LANDING SCREEN ─────────────────────────────────────────",
                                  games_screen_code + "// ── LANDING SCREEN ─────────────────────────────────────────")

    # 3. Add to renderView
    render_view_injection = """
  if (appView === 'games') {
    return <GamesScreen onBack={() => setAppView('landing')} />;
  }
"""
    if "appView === 'games'" not in content:
        content = content.replace("if (appView === 'quiz') {", render_view_injection + "  if (appView === 'quiz') {")

    # 4. Add to LandingScreen Nav
    nav_link = r"<li><a href=\"#whyPsycHelp\" onClick={\(e\) => { e\.preventDefault\(\); setCurrentTab\('healthTips'\); }}>{t\.nav\.whyPsycHelp}<\/a><\/li>"
    new_nav = nav_link.replace("{t.nav.whyPsycHelp}</a></li>", "{t.nav.whyPsycHelp}</a></li>\n          <li><a href=\"#\" onClick={(e) => { e.preventDefault(); onOpenGames(); }}>🎮 Relaksasi</a></li>")
    content = re.sub(nav_link, new_nav, content)

    # Add onOpenGames prop to LandingScreen definition
    content = content.replace("function LandingScreen({ onStartQuiz, onStartChat, onLoginClick }) {",
                              "function LandingScreen({ onStartQuiz, onStartChat, onLoginClick, onOpenGames }) {")
    
    # Pass onOpenGames in App
    content = content.replace("<LandingScreen onStartQuiz={handleStartQuiz} onStartChat={handleStartChat} onLoginClick={() => setAppView('login')} />",
                              "<LandingScreen onStartQuiz={handleStartQuiz} onStartChat={handleStartChat} onLoginClick={() => setAppView('login')} onOpenGames={() => setAppView('games')} />")

    # In QuizScreen, change selected to compare by text because score might not be unique, but actually score is unique per option? 
    # Wait, if options are shuffled, the index is no longer A,B,C,D matching score.
    # We should render them correctly.
    # Previous code: handleOptionClick(opt.score)
    # selected === opt.score
    # That is fine. But wait, `String.fromCharCode(65 + i)` will still assign A,B,C,D sequentially based on their SHUFFLED position. Which is EXACTLY what we want.

    with open('src/App.jsx', 'w') as f:
        f.write(content)

def patch_app_css():
    with open('src/App.css', 'r') as f:
        content = f.read()

    css_injection = """
/* BREATHING GAME */
.breath-circle {
  width: 200px;
  height: 200px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(167, 139, 250, 0.8) 0%, rgba(167, 139, 250, 0) 70%);
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 20px;
  font-weight: bold;
  color: white;
  transition: all 4s ease-in-out;
  box-shadow: 0 0 50px rgba(167, 139, 250, 0.5);
}
.breath-circle.in { transform: scale(2); opacity: 1; }
.breath-circle.hold { transform: scale(2); opacity: 0.8; }
.breath-circle.out { transform: scale(1); opacity: 0.5; }
"""
    if "BREATHING GAME" not in content:
        with open('src/App.css', 'a') as f:
            f.write(css_injection)

if __name__ == '__main__':
    patch_app_jsx()
    patch_app_css()
    print("GamesScreen and Randomizer applied.")
