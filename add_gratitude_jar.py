import re

def update_app_jsx():
    with open('src/App.jsx', 'r') as f:
        content = f.read()

    # 1. Add state variables to QuizScreen
    state_injection = """
  const [jarItems, setJarItems] = useState([]);
  const GRATITUDE_OPTIONS = ["Kesehatan", "Keluarga", "Diri Sendiri", "Hari yang cerah", "Makanan Enak", "Tempat Tinggal", "Teman Baik", "Pekerjaan", "Waktu Istirahat"];
"""
    if "const [jarItems, setJarItems] = useState([]);" not in content:
        content = content.replace('const [currentQ, setCurrentQ] = useState(0);', 
                                 'const [currentQ, setCurrentQ] = useState(0);\n' + state_injection)

    # 2. Change setStep('result') to setStep('game') in handleOptionClick
    content = content.replace("setStep('result');", "setStep('game');")

    # 3. Add the game step JSX
    game_jsx = """
        {/* GAME: GRATITUDE JAR */}
        {step === 'game' && (
          <div className="qfs-game">
            <h2 className="qfs-q-text" style={{marginBottom: '16px'}}>Toples Rasa Syukur</h2>
            <p className="qfs-result-desc" style={{marginBottom: '24px'}}>Sebelum melihat hasil, mari fokus pada hal positif. Pilih 3 hal yang paling kamu syukuri hari ini.</p>
            
            <div className="gratitude-jar-wrap">
               <div className="gratitude-jar">
                  <div className="jar-lid"></div>
                  <div className="jar-glass">
                     {jarItems.map((item, i) => (
                        <div key={i} className="jar-item-bubble">{item}</div>
                     ))}
                  </div>
               </div>
            </div>

            <div className="gratitude-options">
               {GRATITUDE_OPTIONS.map((opt, i) => {
                 const isSelected = jarItems.includes(opt);
                 return (
                   <button 
                     key={i} 
                     className={`gratitude-pill ${isSelected ? 'selected' : ''}`}
                     disabled={isSelected || jarItems.length >= 3}
                     onClick={() => setJarItems([...jarItems, opt])}
                   >
                     {opt}
                   </button>
                 );
               })}
            </div>

            {jarItems.length >= 3 && (
               <button className="qfs-primary-btn" style={{marginTop: '32px', animation: 'fadeUp 0.5s ease forwards'}} onClick={() => {
                 setAnimating(true);
                 setTimeout(() => {
                   setStep('result');
                   setAnimating(false);
                 }, 300);
               }}>
                 Lihat Hasil Aura Mental Saya ✨
               </button>
            )}
          </div>
        )}
"""
    if "GAME: GRATITUDE JAR" not in content:
        content = content.replace("{/* RESULT */}", game_jsx + "\n        {/* RESULT */}")

    # 4. In retake button, reset jarItems
    content = content.replace("setStep('intro'); setAnswers([]); setSelected(null); setCurrentQ(0); setAnimatedScore(0); setResult(null);",
                              "setStep('intro'); setAnswers([]); setSelected(null); setCurrentQ(0); setAnimatedScore(0); setResult(null); setJarItems([]);")

    with open('src/App.jsx', 'w') as f:
        f.write(content)


def update_app_css():
    with open('src/App.css', 'r') as f:
        content = f.read()

    css_injection = """
/* GRATITUDE JAR */
.qfs-game { display: flex; flex-direction: column; align-items: center; width: 100%; text-align: center; }
.gratitude-jar-wrap { margin-bottom: 32px; display: flex; justify-content: center; }
.gratitude-jar { width: 140px; height: 180px; position: relative; display: flex; flex-direction: column; align-items: center; }
.jar-lid { width: 90px; height: 20px; background: #E4E4E7; border-radius: 8px 8px 0 0; z-index: 2; border: 2px solid #D4D4D8; border-bottom: none; }
.jar-glass { width: 100%; flex: 1; background: rgba(255, 255, 255, 0.4); border: 2px solid #E4E4E7; border-radius: 0 0 32px 32px; backdrop-filter: blur(4px); box-shadow: inset 0 -20px 40px rgba(132, 114, 179, 0.1); display: flex; flex-wrap: wrap; align-content: flex-end; justify-content: center; padding: 12px; gap: 4px; overflow: hidden; position: relative; }
.jar-glass::after { content: ''; position: absolute; top: 10px; left: 10px; width: 20px; height: 100px; background: linear-gradient(to bottom, rgba(255,255,255,0.8), transparent); border-radius: 10px; transform: rotate(-15deg); }
.jar-item-bubble { background: var(--purple-light); color: var(--purple-dark); padding: 4px 8px; border-radius: 12px; font-size: 10px; font-weight: bold; animation: popIn 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }

.gratitude-options { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; width: 100%; }
.gratitude-pill { background: white; border: 1px solid var(--border-color); padding: 8px 16px; border-radius: 20px; font-size: 13px; font-weight: 600; color: var(--text-gray); cursor: pointer; transition: 0.2s; }
.gratitude-pill:hover:not(:disabled) { border-color: var(--purple-main); color: var(--purple-main); transform: translateY(-2px); box-shadow: 0 4px 12px rgba(132, 114, 179, 0.15); }
.gratitude-pill.selected { background: var(--purple-main); color: white; border-color: var(--purple-main); opacity: 0.5; transform: scale(0.95); cursor: not-allowed; }

@keyframes popIn {
  from { opacity: 0; transform: scale(0) translateY(-20px); }
  to { opacity: 1; transform: scale(1) translateY(0); }
}
"""
    if "GRATITUDE JAR" not in content:
        with open('src/App.css', 'a') as f:
            f.write(css_injection)

if __name__ == '__main__':
    update_app_jsx()
    update_app_css()
    print("Gratitude Jar applied successfully.")
