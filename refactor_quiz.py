import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

# 1. Update QUIZ_RESULTS with personas
content = content.replace(
    "label: 'Kesehatan Mental Prima!',",
    "label: 'Kesehatan Mental Prima!',\n    persona: 'The Radiant Sun',"
)
content = content.replace(
    "label: 'Cukup Baik, Ada Ruang Tumbuh',",
    "label: 'Cukup Baik, Ada Ruang Tumbuh',\n    persona: 'The Calm Observer',"
)
content = content.replace(
    "label: 'Perlu Lebih Banyak Perhatian',",
    "label: 'Perlu Lebih Banyak Perhatian',\n    persona: 'The Weary Traveler',"
)
content = content.replace(
    "label: 'Lo Perlu Dukungan Lebih',",
    "label: 'Lo Perlu Dukungan Lebih',\n    persona: 'The Storm Survivor',"
)
content = content.replace(
    "label: 'Butuh Bantuan Segera',",
    "label: 'Butuh Bantuan Segera',\n    persona: 'The Healing Soul',"
)


# 2. Add handleOptionClick
new_handlers = """
  const handleOptionClick = (score) => {
    if (animating) return;
    setSelected(score);
    setTimeout(() => {
      setAnimating(true);
      setTimeout(() => {
        const newAnswers = [...answers, score];
        setAnswers(newAnswers);
        if (currentQ < totalQ - 1) {
          setCurrentQ(currentQ + 1);
          setSelected(null);
          setAnimating(false);
        } else {
          const total = newAnswers.reduce((a, b) => a + b, 0);
          const pct = Math.round(100 - (total / (totalQ * 3)) * 100);
          setScorePercent(pct);
          const res = QUIZ_RESULTS.find(r => pct >= r.min && pct <= r.max);
          setResult(res);
          setStep('result');
          setAnimating(false);
        }
      }, 300);
    }, 400); // pause to show selection
  };

  const goNext = () => {
    if (animating) return;
    setAnimating(true);
    setTimeout(() => {
      if (step === 'intro') {
        const shuffled = [...QUIZ_POOL].sort(() => 0.5 - Math.random());
        setQuestions(shuffled.slice(0, 10));
        setStep('question');
        setCurrentQ(0);
        setSelected(null);
      }
      setAnimating(false);
    }, 250);
  };
"""

# Replace the old goNext logic
old_goNext_start = "  const goNext = () => {"
old_goNext_end = "  const q = questions[currentQ];"
part1 = content.split(old_goNext_start)[0]
part2 = content.split("  const q = questions[currentQ];")[1]

content = part1 + new_handlers + "\n  const q = questions[currentQ];" + part2


# 3. Update Question Step render
old_qfs_options = """              {q.options.map((opt, i) => (
                <button
                  key={i}
                  className={`qfs-option ${selected === opt.score ? 'selected' : ''}`}
                  onClick={() => setSelected(opt.score)}
                >
                  <span className="qfs-opt-letter">{String.fromCharCode(65 + i)}</span>
                  {opt.text}
                </button>
              ))}
            </div>
            <button className="qfs-primary-btn" onClick={goNext} disabled={selected === null}>
              {currentQ === totalQ - 1 ? 'Lihat Hasilnya! 🎉' : 'Lanjut →'}
            </button>"""

new_qfs_options = """              {q.options.map((opt, i) => (
                <button
                  key={i}
                  className={`qfs-option ${selected === opt.score ? 'selected' : ''}`}
                  onClick={() => handleOptionClick(opt.score)}
                >
                  <span className="qfs-opt-letter">{String.fromCharCode(65 + i)}</span>
                  {opt.text}
                </button>
              ))}
            </div>"""

content = content.replace(old_qfs_options, new_qfs_options)


# 4. Update Result render (Breathing Aura)
old_result = """            <div className="qfs-ring-wrap">
              <svg viewBox="0 0 140 140" className="qfs-ring">
                <circle cx="70" cy="70" r="58" className="qfs-ring-track" />
                <circle
                  cx="70" cy="70" r="58"
                  className="qfs-ring-fill"
                  strokeDasharray={`${2 * Math.PI * 58}`}
                  strokeDashoffset={`${2 * Math.PI * 58 * (1 - animatedScore / 100)}`}
                  style={{ stroke: result.color }}
                />
              </svg>
              <div className="qfs-ring-inner">
                <span className="qfs-score-num">{animatedScore}%</span>
                <span className="qfs-score-sub">Skor Kamu</span>
              </div>
            </div>

            <span className="qfs-result-emoji">{result.emoji}</span>
            <h2 className="qfs-result-label" style={{ color: result.color }}>{result.label}</h2>"""

new_result = """            <div className="qfs-aura-wrap" style={{ 
               width: '180px', height: '180px', 
               borderRadius: '50%', 
               background: `radial-gradient(circle, ${result.color} 0%, transparent 70%)`,
               margin: '0 auto 24px auto',
               display: 'flex', alignItems: 'center', justifyContent: 'center',
               boxShadow: `0 0 50px ${result.color}88`
            }}>
               <span style={{ fontSize: '72px' }}>{result.emoji}</span>
            </div>
            
            <h3 style={{ color: result.color, margin: 0, textTransform: 'uppercase', letterSpacing: '2px', fontSize: '14px', fontWeight: 'bold' }}>{result.persona}</h3>
            <h2 className="qfs-result-label" style={{ color: 'var(--text-dark)', marginTop: '8px' }}>{result.label}</h2>"""

content = content.replace(old_result, new_result)


with open('src/App.jsx', 'w') as f:
    f.write(content)

