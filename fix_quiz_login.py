import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

# 1. Add pendingView state
state_mod = """  const [appView, setAppView] = useState('landing');
  const [pendingView, setPendingView] = useState(null);
  const [currentUser, setCurrentUser] = useState(null);"""

content = re.sub(
    r"  const \[appView, setAppView\] = useState\('landing'\);\n  const \[currentUser, setCurrentUser\] = useState\(null\);",
    state_mod,
    content
)

# 2. Modify handleDirectChat to not auto-login (handled by wrappers)
handle_chat_start = """  const handleStartChat = () => {
    if (!currentUser) {
      setPendingView('chat');
      setAppView('login');
      return;
    }
    handleDirectChat();
  };

  const handleStartQuiz = () => {
    if (!currentUser) {
      setPendingView('quiz');
      setAppView('login');
      return;
    }
    setAppView('quiz');
  };

  const handleDirectChat = async () => {
    setAppView('chat');"""

content = re.sub(
    r"  const handleDirectChat = async \(\) => \{\n    if \(!currentUser\) \{\n      setAppView\('login'\);\n      return;\n    \}\n    setAppView\('chat'\);",
    handle_chat_start,
    content
)

# 3. Update routing components
login_view = """  if (appView === 'login') {
    return <LoginScreen 
             onLoginSuccess={(u) => { 
               setCurrentUser(u); 
               if (pendingView === 'quiz') {
                 setAppView('quiz');
               } else {
                 handleDirectChat(); 
               }
               setPendingView(null);
             }} 
             onBack={() => setAppView('landing')} 
           />;
  }"""

content = re.sub(
    r"  if \(appView === 'login'\) \{[\s\S]*?  \}",
    login_view,
    content
)

landing_view = """  if (appView === 'landing') {
    return <LandingScreen onStartQuiz={handleStartQuiz} onStartChat={handleStartChat} onLoginClick={() => setAppView('login')} />;
  }"""

content = re.sub(
    r"  if \(appView === 'landing'\) \{[\s\S]*?  \}",
    landing_view,
    content
)

with open('src/App.jsx', 'w') as f:
    f.write(content)

print("Updated login flow for quiz")
