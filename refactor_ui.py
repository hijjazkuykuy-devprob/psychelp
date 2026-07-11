import re

with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'r') as f:
    content = f.read()

# 1. LandingScreen
if 'const { language, setLanguage, t }' not in content.split('function LandingScreen')[1]:
    content = content.replace(
        "function LandingScreen({ onStartQuiz, onStartChat, onLoginClick }) {\n",
        "function LandingScreen({ onStartQuiz, onStartChat, onLoginClick }) {\n  const { language, setLanguage, t } = useContext(LanguageContext);\n  const toggleLang = () => setLanguage(language === 'ID' ? 'EN' : 'ID');\n"
    )
    # Nav
    content = content.replace("About us", "{t.nav.about}")
    content = content.replace("How it works", "{t.nav.howItWorks}")
    content = content.replace("Why PsycHelp", "{t.nav.whyPsycHelp}")
    content = content.replace("Our team", "{t.nav.team}")
    content = content.replace("Blog", "{t.nav.blog}")
    content = content.replace(">Log in<", ">{t.nav.login}<")
    content = content.replace(">Chat Yaya<", ">{t.nav.chatYaya}<")
    # Lang select toggle
    content = content.replace('<div className="lang-select">ID <svg', '<div className="lang-select" onClick={toggleLang} style={{cursor:"pointer"}}>{language} <svg')

    # Hero
    content = content.replace("Your Mental<br />Health Matter", "{t.hero.title.split(' ')[0]} {t.hero.title.split(' ')[1]}<br />{t.hero.title.split(' ').slice(2).join(' ')}")
    # Wait, splitting in JSX is annoying. Let's just do `<h1>{t.hero.title}</h1>` and let css handle it, or use `dangerouslySetInnerHTML`.
    # Let's just use regular replacement for the big strings
    content = content.replace("Your Mental<br />Health Matter", "{t.hero.title}")
    content = content.replace("Here you can find resources, tips, and support to<br/>help you improve your mental health.", "{t.hero.subtitle}")
    content = content.replace("Mulai Kuis", "{t.hero.btnQuiz}")
    # Tips
    content = content.replace("For Your Health", "{t.healthTips.heading}")
    content = content.replace("Mindful Breathing", "{t.healthTips.breathing}")
    content = content.replace("Ambil waktu 5 menit sehari untuk fokus pada napasmu. Ini membantu menurunkan stres dan kecemasan secara efektif.", "{t.healthTips.breathingDesc}")
    content = content.replace("Digital Detox", "{t.healthTips.detox}")
    content = content.replace("Kurangi menatap layar sebelum tidur. Beri jeda pikiranmu dari notifikasi dan nikmati momen ketenangan.", "{t.healthTips.detoxDesc}")
    content = content.replace("Healthy Boundaries", "{t.healthTips.boundaries}")
    content = content.replace("Jangan takut berkata 'tidak'. Menjaga batasan diri adalah bentuk menghargai energi dan kesehatan mentalmu.", "{t.healthTips.boundariesDesc}")

# 2. LoginScreen
if 'function LoginScreen' in content and 'const { t } = useContext(LanguageContext)' not in content.split('function LoginScreen')[1]:
    content = content.replace(
        "function LoginScreen({ onLoginSuccess, onBack }) {\n",
        "function LoginScreen({ onLoginSuccess, onBack }) {\n  const { t } = useContext(LanguageContext);\n"
    )
    content = content.replace("Welcome Back!", "{t.auth.welcomeBack}")
    content = content.replace("Create New Account", "{t.auth.createAccount}")
    content = content.replace('placeholder="Email"', 'placeholder={t.auth.email}')
    content = content.replace('placeholder="Password"', 'placeholder={t.auth.password}')
    content = content.replace('placeholder="Username"', 'placeholder={t.auth.username}')
    # Buttons
    content = content.replace(">Log In<", ">{t.auth.loginBtn}<")
    content = content.replace(">Sign Up<", ">{t.auth.registerBtn}<")
    content = content.replace("Don't have an account?", "{t.auth.noAccount}")
    content = content.replace("Already have an account?", "{t.auth.hasAccount}")
    content = content.replace("Sign Up</a>", "{t.auth.signup}</a>")
    content = content.replace("Log In</a>", "{t.auth.loginTxt}</a>")

# 3. QuizScreen
if 'function QuizScreen' in content and 'const { t } = useContext(LanguageContext)' not in content.split('function QuizScreen')[1]:
    content = content.replace(
        "function QuizScreen({ onComplete, onCancel }) {\n",
        "function QuizScreen({ onComplete, onCancel }) {\n  const { t } = useContext(LanguageContext);\n"
    )
    content = content.replace("Mental Health Quiz", "{t.quiz.title}")
    content = content.replace("Sebelum mulai, yuk kenalan sama kondisi lo dulu. 10 pertanyaan singkat buat gambaran gimana keadaan mental lo sekarang.", "{t.quiz.desc}")
    # Note: I've already replaced 'Mulai Kuis' globally maybe? No, replace here explicitly
    content = content.replace(">Mulai Kuis<", ">{t.quiz.startBtn}<")
    content = content.replace("Menganalisis hasil...", "{t.quiz.loading}")
    content = content.replace("Hasil Kamu", "{t.quiz.resultTitle}")
    content = content.replace("Ulangi Kuis", "{t.quiz.retakeBtn}")
    content = content.replace(">Selesai<", ">{t.quiz.finishBtn}<")

# 4. App Main Chat UI
if '<div className="chat-header">' in content:
    content = content.replace('<div className="chat-header">Chat dengan Yaya</div>', '<div className="chat-header">{t.chat.header}</div>')
    content = content.replace('>Akhiri Obrolan<', '>{t.chat.endChat}<')
    content = content.replace('placeholder="Ketik pesan..."', 'placeholder={t.chat.placeholder}')
    content = content.replace('>Riwayat Obrolan<', '>{t.sidebar.historyTitle}<')
    content = content.replace('>+ Obrolan Baru<', '>{t.sidebar.newChat}<')
    content = content.replace('>Hapus Riwayat<', '>{t.sidebar.clearHistory}<')

# 5. ProfileScreen
if 'function ProfileScreen' in content and 'const { t } = useContext(LanguageContext)' not in content.split('function ProfileScreen')[1]:
    content = content.replace(
        "function ProfileScreen({ currentUser, onLogout, onBack }) {\n",
        "function ProfileScreen({ currentUser, onLogout, onBack }) {\n  const { t } = useContext(LanguageContext);\n"
    )
    content = content.replace(">Profil Saya<", ">{t.profile.title}<")
    content = content.replace(">Log Out<", ">{t.profile.logOut}<")
    content = content.replace(">Pelacak Mood (Coming Soon)<", ">{t.profile.moodTracker}<")
    content = content.replace(">Obrolan Suara (Coming Soon)<", ">{t.profile.voiceChat}<")
    content = content.replace(">Tutup<", ">{t.profile.close}<")

# 6. Yaya Prompt Injection
content = content.replace(
    'const systemMessage = { role: "system", content: "You are Yaya',
    'const systemMessage = { role: "system", content: t.chat.sysPrompt || "You are Yaya'
)

# Also update the initial bot greeting
content = content.replace(
    "{ role: 'assistant', content: 'Halo! Aku Yaya. Gimana perasaanmu hari ini? Ada yang mau diceritain?' }",
    "{ role: 'assistant', content: t.chat.botGreeting }"
)


with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'w') as f:
    f.write(content)

print("Refactor complete.")
