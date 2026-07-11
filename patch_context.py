import re

with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'r') as f:
    content = f.read()

# Add imports
if 'from "./locales"' not in content:
    content = content.replace("import './App.css';", "import './App.css';\nimport { locales } from './locales';\n\nexport const LanguageContext = React.createContext();")

# App component state
if 'const [language, setLanguage]' not in content:
    content = content.replace(
        "export default function App() {\n",
        "export default function App() {\n  const [language, setLanguage] = useState('ID');\n  const t = locales[language];\n"
    )

# App Provider wrap
if '<LanguageContext.Provider' not in content:
    content = content.replace(
        "return (\n    <div className=\"app-container\">",
        "return (\n    <LanguageContext.Provider value={{ language, setLanguage, t }}>\n    <div className=\"app-container\">"
    )
    # close provider at the very end
    content = re.sub(r'(</div>\n\s*);\n}\n*$', r'</div>\n    </LanguageContext.Provider>\n  );\n}', content)


with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'w') as f:
    f.write(content)
