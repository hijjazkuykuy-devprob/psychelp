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
    if "const shuffledWithOpts" not in content:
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
  const [breathPhase, setBreathPhase] = useState('in'); 
  const [tarotSelected, setTarotSelected] = useState(null);
  const [tarotFlipped, setTarotFlipped] = useState(false);

  const TAROT_CARDS = [
    { title: "The Star 🌟", desc: "Harapan dan Pemulihan. Hari ini adalah awal yang baik untuk memaafkan dirimu sendiri." },
    { title: "The Sun ☀️", desc: "Kehangatan dan Energi. Sesuatu yang baik akan terjadi jika kamu berfokus pada hal positif." },
    { title: "The Moon 🌙", desc: "Intuisi. Jangan abaikan perasaanmu hari ini. Dengarkan apa yang tubuhmu butuhkan." }
  ];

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

  if (activeGame === 'tarot') {
    return (
      <div className="quiz-fullscreen" style={{ flexDirection: 'column', background: 'var(--bg-main)', color: 'var(--text-dark)' }}>
        <button className="qfs-close-btn" onClick={() => { setActiveGame(null); setTarotSelected(null); setTarotFlipped(false); }}>✕</button>
        <h2 style={{ marginBottom: '16px', fontFamily: "'Fraunces', serif", fontSize: '32px' }}>Pilih Kartumu Hari Ini</h2>
        <p style={{ marginBottom: '40px', color: 'var(--text-gray)' }}>Satu pesan alam semesta khusus untuk kesehatan mentalmu hari ini.</p>
        
        <div style={{ display: 'flex', gap: '20px', justifyContent: 'center' }}>
          {[0, 1, 2].map((idx) => {
             const isThisSelected = tarotSelected === idx;
             const isOtherSelected = tarotSelected !== null && !isThisSelected;
             
             return (
               <div 
                 key={idx} 
                 className={`tarot-card ${isThisSelected ? 'selected' : ''} ${isOtherSelected ? 'hidden' : ''}`}
                 onClick={() => {
                   if (tarotSelected !== null) return;
                   setTarotSelected(idx);
                   setTimeout(() => setTarotFlipped(true), 600);
                 }}
               >
                 <div className={`tarot-inner ${isThisSelected && tarotFlipped ? 'flipped' : ''}`}>
                    <div className="tarot-front">
                      <div className="tarot-pattern">🔮</div>
                    </div>
                    <div className="tarot-back">
                      <h3 style={{ margin: '0 0 16px 0', fontSize: '24px' }}>{TAROT_CARDS[idx].title}</h3>
                      <p style={{ fontSize: '14px', lineHeight: '1.6' }}>{TAROT_CARDS[idx].desc}</p>
                    </div>
                 </div>
               </div>
             )
          })}
        </div>
        
        {tarotFlipped && (
          <button className="btn-primary-pill" style={{ marginTop: '40px', animation: 'fadeUp 0.5s ease forwards' }} onClick={() => { setTarotSelected(null); setTarotFlipped(false); }}>
            Main Lagi
          </button>
        )}
      </div>
    );
  }

  return (
    <div className="landing-screen" style={{ background: 'var(--bg-main)', minHeight: '100vh' }}>
      <nav className="landing-nav">
        <div className="nav-logo" onClick={onBack} style={{cursor: 'pointer'}}>
          <img src="/logo.png" alt="PsycHelp Logo" />
          <span>Kembali ke Beranda</span>
        </div>
      </nav>
      <div className="landing-main" style={{ paddingTop: '100px' }}>
        <h1 className="hero-title" style={{ textAlign: 'center' }}>Pusat Relaksasi</h1>
        <p className="hero-subtitle" style={{ textAlign: 'center', marginBottom: '60px' }}>Pilih mini-game untuk menenangkan pikiranmu sejenak.</p>
        
        <div className="tips-grid" style={{ maxWidth: '1000px', margin: '0 auto' }}>
          <div className="tip-card" onClick={() => setActiveGame('tarot')} style={{ cursor: 'pointer', textAlign: 'center', padding: '40px', background: 'linear-gradient(135deg, #FFF0F5 0%, #E6E6FA 100%)', border: '1px solid #D8BFD8' }}>
            <span style={{ fontSize: '64px', display: 'block', marginBottom: '16px' }}>🎴</span>
            <h3>Kartu Tarot Afirmasi</h3>
            <p>Pilih satu kartu untuk menerima pesan alam semesta yang menenangkan pikiranmu hari ini.</p>
            <button className="btn-primary-pill" style={{ marginTop: '20px', background: '#9370DB' }}>Buka Kartu</button>
          </div>
          <div className="tip-card" onClick={() => setActiveGame('breath')} style={{ cursor: 'pointer', textAlign: 'center', padding: '40px' }}>
            <span style={{ fontSize: '64px', display: 'block', marginBottom: '16px' }}>🌬️</span>
            <h3>Breathing Sync</h3>
            <p>Latihan pernapasan 4-7-8 untuk menurunkan detak jantung secara instan.</p>
            <button className="btn-primary-pill" style={{ marginTop: '20px' }}>Mulai Napas</button>
          </div>
        </div>
      </div>
    </div>
  );
}

"""
    if "function GamesScreen" not in content:
        content = content.replace("// ── MAIN APP ─────────────────────────────────────────────",
                                  games_screen_code + "// ── MAIN APP ─────────────────────────────────────────────")

    # 3. Add to renderView
    render_view_injection = """
  if (appView === 'games') {
    return <GamesScreen onBack={() => setAppView('landing')} />;
  }
"""
    if "appView === 'games'" not in content:
        content = content.replace("if (appView === 'quiz') {", render_view_injection + "  if (appView === 'quiz') {")

    # 4. Add to LandingScreen Nav
    if "🎮 Relaksasi" not in content:
        nav_link = r"<li><a href=\"#whyPsycHelp\" onClick={\(e\) => { e\.preventDefault\(\); setCurrentTab\('healthTips'\); }}>{t\.nav\.whyPsycHelp}<\/a><\/li>"
        new_nav = "{t.nav.whyPsycHelp}</a></li>\n          <li><a href=\"#\" onClick={(e) => { e.preventDefault(); onOpenGames(); }}>🎮 Relaksasi</a></li>"
        content = re.sub(nav_link, new_nav, content)

    # Add onOpenGames prop to LandingScreen definition
    if "onOpenGames" not in content.split("function LandingScreen")[1].split("{")[0]:
        content = content.replace("function LandingScreen({ onStartQuiz, onStartChat, onLoginClick }) {",
                                  "function LandingScreen({ onStartQuiz, onStartChat, onLoginClick, onOpenGames }) {")
        
        content = content.replace("<LandingScreen onStartQuiz={handleStartQuiz} onStartChat={handleStartChat} onLoginClick={() => setAppView('login')} />",
                                  "<LandingScreen onStartQuiz={handleStartQuiz} onStartChat={handleStartChat} onLoginClick={() => setAppView('login')} onOpenGames={() => setAppView('games')} />")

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

/* TAROT GAME */
.tarot-card {
  width: 180px;
  height: 280px;
  perspective: 1000px;
  cursor: pointer;
  transition: transform 0.5s ease, opacity 0.5s ease;
}
.tarot-card:hover:not(.selected):not(.hidden) {
  transform: translateY(-10px);
}
.tarot-card.selected {
  transform: scale(1.2) translateY(-20px);
  z-index: 10;
}
.tarot-card.hidden {
  opacity: 0;
  pointer-events: none;
  transform: scale(0.8);
}
.tarot-inner {
  width: 100%;
  height: 100%;
  position: relative;
  transition: transform 0.8s;
  transform-style: preserve-3d;
  box-shadow: 0 10px 30px rgba(0,0,0,0.15);
  border-radius: 16px;
}
.tarot-inner.flipped {
  transform: rotateY(180deg);
}
.tarot-front, .tarot-back {
  position: absolute;
  width: 100%;
  height: 100%;
  -webkit-backface-visibility: hidden;
  backface-visibility: hidden;
  border-radius: 16px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 20px;
  text-align: center;
}
.tarot-front {
  background: linear-gradient(135deg, #1E1B4B 0%, #312E81 100%);
  border: 2px solid #818CF8;
}
.tarot-pattern {
  font-size: 64px;
  opacity: 0.8;
  animation: floatUp 3s infinite ease-in-out;
}
.tarot-back {
  background: white;
  border: 2px solid var(--purple-main);
  transform: rotateY(180deg);
  color: var(--text-dark);
}
@keyframes floatUp {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}
"""
    if "TAROT GAME" not in content:
        with open('src/App.css', 'a') as f:
            f.write(css_injection)

if __name__ == '__main__':
    patch_app_jsx()
    patch_app_css()
    print("GamesScreen and Tarot applied.")
