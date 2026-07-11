css_content = """
/* ============================================================
   PsycHelp — Light Premium Wellness App UI
   Design: Clean, bright, airy, light purple/pink accents
   ============================================================ */
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400;1,9..144,600&display=swap');

:root {
  --purple-main: #8472B3;
  --purple-light: #F0EAF8;
  --purple-dark: #645496;
  --pink-accent: #E5A8D3;
  --pink-light: #FCE8F5;
  --text-dark: #2C2C35;
  --text-gray: #7A7A8C;
  --bg-main: #FDFDFD;
  --bg-card: rgba(255, 255, 255, 0.7);
  --border-color: rgba(132, 114, 179, 0.15);
}

* { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Plus Jakarta Sans', sans-serif; }

body { background: var(--bg-main); color: var(--text-dark); overflow: hidden; }

button { cursor: pointer; border: none; background: transparent; }

/* ── LANDING SCREEN ───────────────────────────────────────── */
.landing-screen {
  height: 100vh; width: 100vw; display: flex; flex-direction: column;
  background: var(--bg-main); position: relative; overflow-y: auto; overflow-x: hidden;
}

.landing-nav {
  display: flex; justify-content: space-between; align-items: center;
  padding: 24px 60px; position: relative; z-index: 10;
}

.nav-logo { display: flex; align-items: center; gap: 12px; }
.nav-logo img { width: 32px; height: 32px; }
.nav-logo span { font-family: 'Fraunces', serif; font-size: 24px; font-weight: 600; color: var(--purple-dark); }

.nav-links { display: flex; gap: 36px; list-style: none; }
.nav-links a { text-decoration: none; color: var(--text-dark); font-weight: 500; font-size: 15px; transition: color 0.2s; }
.nav-links a:hover { color: var(--purple-main); }

.nav-actions { display: flex; align-items: center; gap: 24px; }
.lang-select { display: flex; align-items: center; gap: 6px; font-weight: 600; font-size: 14px; color: var(--text-dark); cursor: pointer; }
.nav-subscribe-btn {
  background: var(--purple-light); color: var(--purple-dark);
  padding: 10px 24px; border-radius: 40px; font-weight: 600; font-size: 14px;
  transition: all 0.2s;
}
.nav-subscribe-btn:hover { background: var(--purple-main); color: white; }

.landing-main { display: flex; padding: 20px 60px 40px; position: relative; z-index: 5; flex: 1; }

.hero-content { flex: 1; padding-top: 60px; max-width: 600px; z-index: 2; }
.hero-title {
  font-size: 72px; font-family: 'Plus Jakarta Sans', sans-serif; font-weight: 800; line-height: 1.1; color: var(--text-dark); margin-bottom: 24px; letter-spacing: -1px;
}
.circled-text { position: relative; display: inline-block; }
.circle-sketch { position: absolute; top: -10%; left: -5%; width: 110%; height: 120%; z-index: -1; pointer-events: none; }

.hero-subtitle { font-size: 18px; color: var(--text-gray); line-height: 1.6; margin-bottom: 40px; font-weight: 400; }

.hero-cta { display: flex; align-items: center; gap: 24px; }
.btn-text-icon {
  display: flex; align-items: center; gap: 10px; color: var(--text-gray); font-size: 16px; font-weight: 600;
  padding: 14px 28px; border-radius: 40px; background: white; box-shadow: 0 4px 12px rgba(0,0,0,0.03); transition: all 0.2s;
}
.btn-text-icon:hover { color: var(--purple-main); box-shadow: 0 6px 16px rgba(132, 114, 179, 0.15); transform: translateY(-2px); }

.btn-primary-pill {
  background: var(--purple-main); color: white; padding: 14px 32px; border-radius: 40px;
  font-size: 16px; font-weight: 600; transition: all 0.2s; box-shadow: 0 8px 20px rgba(132, 114, 179, 0.3);
}
.btn-primary-pill:hover { background: var(--purple-dark); transform: translateY(-2px); box-shadow: 0 10px 24px rgba(132, 114, 179, 0.4); }

.hero-visuals { flex: 1; position: relative; display: flex; justify-content: center; align-items: center; }
.blob-purple-light { position: absolute; width: 450px; height: 450px; background: radial-gradient(circle, var(--purple-light) 0%, transparent 70%); top: -10%; right: -10%; border-radius: 50%; z-index: -1; }
.blob-pink { position: absolute; width: 350px; height: 350px; background: radial-gradient(circle, var(--pink-light) 0%, transparent 70%); bottom: -5%; left: 0; border-radius: 50%; z-index: -1; }
.blob-purple-dark { position: absolute; width: 250px; height: 250px; background: radial-gradient(circle, rgba(132, 114, 179, 0.15) 0%, transparent 70%); top: 40%; right: 20%; border-radius: 50%; z-index: -1; }
.star-shape {
  position: absolute; width: 200px; height: 200px; background: var(--purple-light); right: 10%; top: 20%;
  clip-path: polygon(50% 0%, 61% 35%, 98% 35%, 68% 57%, 79% 91%, 50% 70%, 21% 91%, 32% 57%, 2% 35%, 39% 35%);
  box-shadow: inset 0 0 40px rgba(0,0,0,0.1);
  transform: rotate(15deg);
}

.landing-cards {
  display: flex; gap: 20px; padding: 0 60px 40px; margin-top: -60px; z-index: 10; position: relative; justify-content: flex-end;
}

.glass-card {
  background: var(--bg-card); backdrop-filter: blur(20px); border: 1px solid var(--border-color);
  border-radius: 24px; padding: 24px; color: var(--text-dark); box-shadow: 0 10px 30px rgba(0,0,0,0.03);
  display: flex; flex-direction: column; justify-content: space-between;
}
.card-blank { width: 320px; height: 160px; background: linear-gradient(135deg, var(--purple-light), var(--pink-light)); }
.card-specialist { width: 340px; height: 160px; justify-content: center; }
.card-specialist p { font-size: 16px; font-weight: 500; line-height: 1.4; color: var(--text-dark); margin-bottom: 12px; }
.btn-circle { width: 40px; height: 40px; border-radius: 50%; background: var(--purple-light); color: var(--purple-main); display: flex; justify-content: center; align-items: center; font-size: 20px; transition: 0.2s; }
.btn-circle:hover { background: var(--purple-main); color: white; }

.card-community { width: 360px; height: 160px; }
.card-top { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 16px; }
.card-top h4 { font-size: 18px; font-weight: 700; color: var(--text-dark); line-height: 1.3; }
.avatar-circle { width: 40px; height: 40px; border-radius: 50%; background: #FFDAB9; display: flex; justify-content: center; align-items: center; font-size: 24px; }
.card-community p { font-size: 13px; color: var(--text-gray); line-height: 1.5; }

/* ── APP / CHAT LAYOUT ────────────────────────────────────── */
.app-container { display: flex; height: 100vh; background: var(--bg-main); }
.app-container::before {
  content: ''; position: fixed; top: -20%; left: -10%; width: 50vw; height: 50vw;
  background: radial-gradient(ellipse, var(--purple-light) 0%, transparent 70%);
  border-radius: 50%; pointer-events: none; z-index: 0;
}

/* Sidebar */
.sidebar {
  width: 280px; background: white; border-right: 1px solid var(--border-color);
  padding: 24px; display: flex; flex-direction: column; gap: 20px; z-index: 10;
  transition: width 0.3s ease, padding 0.3s ease; overflow: hidden;
}
.sidebar.hidden { width: 0; padding: 24px 0; border: none; }

.sidebar-logo { display: flex; align-items: center; justify-content: center; padding-bottom: 16px; border-bottom: 1px solid var(--border-color); }
.sidebar-logo img { width: 140px; object-fit: contain; }

.new-chat-btn {
  width: 100%; padding: 12px 16px; background: var(--purple-main); color: white;
  border-radius: 12px; font-weight: 600; font-size: 14px; display: flex; align-items: center; gap: 8px;
  transition: all 0.2s; box-shadow: 0 4px 12px rgba(132, 114, 179, 0.2);
}
.new-chat-btn:hover { background: var(--purple-dark); transform: translateY(-1px); }

.sidebar-quiz-result {
  display: flex; align-items: center; gap: 12px; padding: 14px; background: var(--purple-light);
  border-radius: 14px; border: 1px solid var(--border-color);
}
.sqr-emoji { font-size: 24px; }
.sqr-score { font-family: 'Fraunces', serif; font-size: 22px; font-weight: 700; color: var(--purple-dark); display: block; }
.sqr-label { font-size: 11px; font-weight: 600; color: var(--text-gray); display: block; margin-top: 2px; }
.sqr-retake { margin-left: auto; width: 32px; height: 32px; background: white; border-radius: 8px; display: flex; justify-content: center; align-items: center; font-size: 14px; transition: 0.2s; border: 1px solid var(--border-color); }
.sqr-retake:hover { background: var(--purple-light); }

.affirmation-card { background: var(--pink-light); border-radius: 14px; padding: 14px; border: 1px solid rgba(229, 168, 211, 0.3); }
.affirmation-label { font-size: 10px; font-weight: 700; color: #D86CA3; text-transform: uppercase; letter-spacing: 1px; display: block; margin-bottom: 6px; }
.affirmation-text { font-size: 13px; color: var(--text-dark); font-style: italic; line-height: 1.5; }

.history-section { flex: 1; display: flex; flex-direction: column; overflow: hidden; }
.sidebar-section-title { font-size: 11px; font-weight: 700; color: var(--text-gray); text-transform: uppercase; margin-bottom: 12px; letter-spacing: 1px; }
.sidebar-history { display: flex; flex-direction: column; gap: 4px; overflow-y: auto; }
.history-item { padding: 10px 12px; border-radius: 8px; font-size: 13px; color: var(--text-gray); font-weight: 500; cursor: pointer; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; transition: 0.2s; }
.history-item:hover { background: var(--purple-light); color: var(--purple-dark); }
.history-item.active { background: var(--purple-main); color: white; }

/* Main Chat Area */
.chat-main { flex: 1; display: flex; flex-direction: column; z-index: 5; background: var(--bg-main); }

.chat-header {
  display: flex; justify-content: space-between; align-items: center; padding: 16px 32px;
  background: rgba(253, 253, 253, 0.8); backdrop-filter: blur(12px); border-bottom: 1px solid var(--border-color); z-index: 10;
}
.header-left { display: flex; align-items: center; gap: 16px; }
.sidebar-toggle { display: flex; flex-direction: column; gap: 5px; padding: 8px; border-radius: 8px; }
.sidebar-toggle span { width: 20px; height: 2px; background: var(--text-gray); border-radius: 2px; }
.sidebar-toggle:hover { background: var(--purple-light); }
.chat-header-info { display: flex; align-items: center; gap: 12px; }
.ai-avatar { width: 44px; height: 44px; background: var(--purple-light); border-radius: 50%; display: flex; justify-content: center; align-items: center; font-size: 22px; border: 2px solid white; box-shadow: 0 2px 8px rgba(0,0,0,0.05); }
.online-dot { position: absolute; bottom: 0; right: 0; width: 12px; height: 12px; background: #34d399; border-radius: 50%; border: 2px solid white; }
.ai-name { font-family: 'Fraunces', serif; font-size: 18px; font-weight: 700; color: var(--text-dark); }
.ai-status { font-size: 12px; color: #34d399; font-weight: 600; }

.header-right { display: flex; align-items: center; gap: 12px; }
.header-quiz-badge { padding: 6px 14px; background: #FEF3C7; color: #D97706; border-radius: 20px; font-size: 12px; font-weight: 700; cursor: pointer; }
.clear-btn { width: 36px; height: 36px; background: white; border: 1px solid var(--border-color); border-radius: 10px; font-size: 16px; display: flex; justify-content: center; align-items: center; transition: 0.2s; box-shadow: 0 2px 6px rgba(0,0,0,0.02); }
.clear-btn:hover { background: #FEE2E2; border-color: #FCA5A5; }

/* Messages */
.messages-container { flex: 1; overflow-y: auto; padding: 32px 40px; display: flex; flex-direction: column; gap: 24px; }
.message-row { display: flex; align-items: flex-end; gap: 12px; }
.ai-row { flex-direction: row; }
.user-row { flex-direction: row-reverse; }

.msg-avatar { width: 36px; height: 36px; border-radius: 50%; display: flex; justify-content: center; align-items: center; font-size: 16px; box-shadow: 0 2px 6px rgba(0,0,0,0.05); }
.ai-av { background: var(--purple-light); border: 2px solid white; }
.user-av { background: var(--purple-main); color: white; font-weight: 700; font-size: 14px; }

.message-content-wrapper { display: flex; flex-direction: column; gap: 6px; max-width: 70%; }
.ai-row .message-content-wrapper { align-items: flex-start; }
.user-row .message-content-wrapper { align-items: flex-end; }

.msg-sender { font-size: 12px; font-weight: 700; color: var(--text-gray); padding: 0 4px; }

.message-bubble { padding: 14px 18px; border-radius: 20px; font-size: 15px; line-height: 1.6; word-break: break-word; box-shadow: 0 2px 8px rgba(0,0,0,0.02); }
.ai-bubble { background: white; color: var(--text-dark); border: 1px solid var(--border-color); border-bottom-left-radius: 6px; }
.user-bubble { background: var(--purple-main); color: white; border-bottom-right-radius: 6px; }

.msg-time { font-size: 11px; color: var(--text-gray); padding: 0 4px; }

.typing-bubble { display: flex; gap: 6px; align-items: center; padding: 16px 20px; background: white; border: 1px solid var(--border-color); border-radius: 20px; border-bottom-left-radius: 6px; }
.typing-dot { width: 8px; height: 8px; background: var(--purple-main); border-radius: 50%; animation: typing 1.4s infinite ease-in-out both; }
.typing-dot:nth-child(1) { animation-delay: -0.32s; }
.typing-dot:nth-child(2) { animation-delay: -0.16s; }
@keyframes typing { 0%, 80%, 100% { transform: scale(0); } 40% { transform: scale(1); } }

/* Input Area */
.quick-replies { display: flex; gap: 10px; padding: 0 40px 12px; overflow-x: auto; }
.quick-reply-btn { padding: 8px 16px; background: white; border: 1px solid var(--purple-main); color: var(--purple-main); border-radius: 20px; font-size: 13px; font-weight: 600; transition: 0.2s; white-space: nowrap; }
.quick-reply-btn:hover { background: var(--purple-main); color: white; }

.input-area { padding: 0 40px 24px; background: var(--bg-main); }
.input-wrapper { display: flex; align-items: flex-end; gap: 12px; background: white; border: 1px solid var(--border-color); border-radius: 24px; padding: 12px 16px; box-shadow: 0 4px 12px rgba(0,0,0,0.02); transition: 0.2s; }
.input-wrapper:focus-within { border-color: var(--purple-main); box-shadow: 0 4px 16px rgba(132, 114, 179, 0.15); }

.message-textarea { flex: 1; border: none; outline: none; background: transparent; font-size: 15px; color: var(--text-dark); resize: none; max-height: 120px; padding: 8px 0; }
.message-textarea::placeholder { color: #A1A1AA; }

.send-btn { width: 44px; height: 44px; background: var(--purple-main); border-radius: 50%; display: flex; justify-content: center; align-items: center; color: white; transition: 0.2s; box-shadow: 0 4px 12px rgba(132, 114, 179, 0.3); }
.send-btn:hover:not(:disabled) { background: var(--purple-dark); transform: scale(1.05); }
.send-btn:disabled { background: #E4E4E7; box-shadow: none; cursor: not-allowed; }
.send-btn svg { width: 18px; height: 18px; fill: white; }

.input-hint { font-size: 12px; color: var(--text-gray); text-align: center; margin-top: 12px; }

/* ── QUIZ SCREEN ────────────────────────────────────────── */
.quiz-fullscreen {
  position: fixed; inset: 0; background: var(--bg-main); display: flex; justify-content: center; align-items: center; z-index: 100;
}
.qfs-blob { position: absolute; border-radius: 50%; filter: blur(60px); z-index: -1; }
.qfs-blob-1 { width: 400px; height: 400px; background: var(--purple-light); top: -10%; right: -10%; }
.qfs-blob-2 { width: 300px; height: 300px; background: var(--pink-light); bottom: -10%; left: -5%; }

.qfs-card {
  background: rgba(255, 255, 255, 0.85); backdrop-filter: blur(24px); border: 1px solid var(--border-color);
  border-radius: 32px; padding: 48px; width: 100%; max-width: 600px; box-shadow: 0 20px 40px rgba(132, 114, 179, 0.08);
  transition: opacity 0.3s, transform 0.3s;
}
.qfs-card.fading { opacity: 0; transform: translateY(-10px); }

.qfs-logo img { width: 120px; margin-bottom: 24px; }

.qfs-intro, .qfs-question, .qfs-result { display: flex; flex-direction: column; align-items: center; text-align: center; }

.qfs-big-emoji { font-size: 64px; margin-bottom: 16px; }
.qfs-intro h1 { font-family: 'Fraunces', serif; font-size: 32px; color: var(--text-dark); margin-bottom: 16px; }
.qfs-intro p { font-size: 16px; color: var(--text-gray); line-height: 1.6; margin-bottom: 24px; }
.qfs-meta { display: flex; gap: 12px; margin-bottom: 24px; }
.qfs-meta span { background: var(--purple-light); color: var(--purple-dark); padding: 6px 14px; border-radius: 20px; font-size: 13px; font-weight: 600; }
.qfs-note { font-size: 14px !important; color: var(--text-gray) !important; font-style: italic; }

.qfs-primary-btn {
  background: var(--purple-main); color: white; padding: 16px 32px; border-radius: 40px;
  font-size: 16px; font-weight: 600; width: 100%; max-width: 300px; margin-top: 16px;
  transition: 0.2s; box-shadow: 0 8px 20px rgba(132, 114, 179, 0.25);
}
.qfs-primary-btn:hover:not(:disabled) { background: var(--purple-dark); transform: translateY(-2px); }
.qfs-primary-btn:disabled { background: #E4E4E7; box-shadow: none; cursor: not-allowed; }

.qfs-secondary-btn {
  background: white; color: var(--text-gray); border: 1px solid #E4E4E7; padding: 14px 32px; border-radius: 40px;
  font-size: 15px; font-weight: 600; width: 100%; max-width: 300px; margin-top: 12px; transition: 0.2s;
}
.qfs-secondary-btn:hover { background: #F4F4F5; color: var(--text-dark); }

.qfs-progress-wrap { width: 100%; height: 6px; background: #F4F4F5; border-radius: 3px; margin-bottom: 16px; overflow: hidden; }
.qfs-progress-bar { height: 100%; background: var(--purple-main); transition: width 0.3s ease; }
.qfs-counter { font-size: 14px; font-weight: 700; color: var(--purple-main); margin-bottom: 16px; }

.qfs-q-emoji { font-size: 48px; margin-bottom: 16px; }
.qfs-q-text { font-family: 'Fraunces', serif; font-size: 24px; color: var(--text-dark); margin-bottom: 32px; line-height: 1.4; }

.qfs-options { display: flex; flex-direction: column; gap: 12px; width: 100%; margin-bottom: 32px; }
.qfs-option {
  display: flex; align-items: center; gap: 16px; padding: 16px 20px; background: white; border: 1px solid var(--border-color);
  border-radius: 16px; font-size: 16px; color: var(--text-dark); font-weight: 500; text-align: left; transition: 0.2s; cursor: pointer;
}
.qfs-option:hover { background: var(--purple-light); border-color: var(--purple-main); }
.qfs-option.selected { background: var(--purple-main); color: white; border-color: var(--purple-main); }
.qfs-opt-letter { width: 32px; height: 32px; background: #F4F4F5; color: var(--text-gray); border-radius: 50%; display: flex; justify-content: center; align-items: center; font-weight: 700; font-size: 14px; }
.qfs-option.selected .qfs-opt-letter { background: rgba(255,255,255,0.2); color: white; }

.qfs-ring-wrap { position: relative; width: 160px; height: 160px; margin: 0 auto 24px; }
.qfs-ring { width: 100%; height: 100%; transform: rotate(-90deg); }
.qfs-ring-track { fill: none; stroke: #F4F4F5; stroke-width: 8; }
.qfs-ring-fill { fill: none; stroke-width: 8; stroke-linecap: round; transition: stroke-dashoffset 1.5s ease-out; }
.qfs-ring-inner { position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: center; align-items: center; }
.qfs-score-num { font-family: 'Fraunces', serif; font-size: 36px; font-weight: 700; color: var(--text-dark); }
.qfs-score-sub { font-size: 12px; color: var(--text-gray); font-weight: 600; text-transform: uppercase; }

.qfs-result-emoji { font-size: 48px; margin-bottom: 8px; }
.qfs-result-label { font-family: 'Fraunces', serif; font-size: 28px; margin-bottom: 12px; }
.qfs-result-desc { font-size: 15px; color: var(--text-gray); line-height: 1.6; margin-bottom: 32px; }

.qfs-tips { background: var(--purple-light); border-radius: 16px; padding: 24px; text-align: left; width: 100%; margin-bottom: 32px; }
.qfs-tips-title { font-size: 14px; font-weight: 700; color: var(--purple-dark); margin-bottom: 16px; display: block; }
.qfs-tip-item { display: flex; align-items: flex-start; gap: 12px; margin-bottom: 12px; font-size: 14px; color: var(--text-dark); line-height: 1.5; }
.qfs-tip-item:last-child { margin-bottom: 0; }
.qfs-tip-dot { width: 8px; height: 8px; border-radius: 50%; margin-top: 6px; flex-shrink: 0; }
"""
with open('src/App.css', 'w') as f:
    f.write(css_content)
print("Updated App.css")
