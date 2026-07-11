import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

# Update LandingScreen function signature and calls
content = content.replace('function LandingScreen({ onStart }) {', 'function LandingScreen({ onStartQuiz, onStartChat }) {')
content = content.replace('onClick={onStart}>Chat Yaya</button>', 'onClick={onStartChat}>Chat Yaya</button>')
content = content.replace('onClick={onStart}>\n              Mulai Kuis', 'onClick={onStartQuiz}>\n              Mulai Kuis')

# Add "For Your Health" section to LandingScreen
health_section = """      </div>

      <div className="health-tips-section">
        <h2 className="section-heading">For Your Health</h2>
        <div className="tips-grid">
          <div className="tip-card">
            <span className="tip-icon">🧘‍♀️</span>
            <h3>Mindful Breathing</h3>
            <p>Ambil waktu 5 menit sehari untuk fokus pada napasmu. Ini membantu menurunkan stres dan kecemasan secara efektif.</p>
          </div>
          <div className="tip-card">
            <span className="tip-icon">📵</span>
            <h3>Digital Detox</h3>
            <p>Kurangi menatap layar sebelum tidur. Beri jeda pikiranmu dari notifikasi dan nikmati momen ketenangan.</p>
          </div>
          <div className="tip-card">
            <span className="tip-icon"> Boundaries</span>
            <h3>Healthy Boundaries</h3>
            <p>Jangan takut berkata 'tidak'. Menjaga batasan diri adalah bentuk menghargai energi dan kesehatan mentalmu.</p>
          </div>
        </div>
      </div>
    </div>
  );
}"""

content = re.sub(r'      </div>\n    </div>\n  \);\n}', health_section, content)

# Update App component
app_code_addition = """
  const handleDirectChat = async () => {
    setAppView('chat');
    setQuizResult(null); // Clear previous quiz result if any
    const newChat = await initChat();
    setChat(newChat);
    if (newChat) {
      const starterText = "Halo Yaya! Gue pengen ngobrol santai aja nih.";
      setMessages([{ id: Date.now(), role: 'user', text: starterText, time: getTime() }]);
      setIsLoading(true);
      setStreamingText('');
      try {
        const res = await newChat.sendMessageStream(starterText);
        let fullText = '';
        setIsLoading(false);
        for await (const chunk of res.stream) { fullText += chunk.text(); setStreamingText(fullText); }
        setMessages(prev => [...prev, { id: Date.now() + 1, role: 'ai', text: fullText, time: getTime() }]);
        setStreamingText('');
        setShowQuickReplies(true);
      } catch (err) {
        setIsLoading(false);
        setStreamingText('');
        setMessages(prev => [...prev, { id: Date.now() + 1, role: 'ai', text: 'Halo! Ada yang pengen diceritain? Gue dengerin.', time: getTime() }]);
      }
    }
  };

  // ── LANDING VIEW ────────────────────────────────────────
  if (appView === 'landing') {
    return <LandingScreen onStartQuiz={() => setAppView('quiz')} onStartChat={handleDirectChat} />;
  }"""

# Replace the Landing View return statement and add handleDirectChat
content = re.sub(
    r"  // ── LANDING VIEW ────────────────────────────────────────\n  if \(appView === 'landing'\) {\n    return <LandingScreen onStart=\{\(\) => setAppView\('quiz'\)\} />;\n  }",
    app_code_addition,
    content
)

with open('src/App.jsx', 'w') as f:
    f.write(content)

print("App.jsx updated!")
