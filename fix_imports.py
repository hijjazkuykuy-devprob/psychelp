import re

with open('src/App.jsx', 'r') as f:
    content = f.read()

# Remove the incorrectly placed imports
content = content.replace("import React, { useState, useRef, useEffect, useContext } from 'react';\n", "")
content = content.replace("import { GoogleGenerativeAI } from '@google/generative-ai';\n", "")
content = content.replace("import './App.css';\n", "")
content = content.replace("import { locales } from './locales';\n\nexport const LanguageContext = React.createContext();\n", "")

# Add them at the very top
top_imports = """import React, { useState, useRef, useEffect, useContext } from 'react';
import { GoogleGenerativeAI } from '@google/generative-ai';
import './App.css';
import { locales } from './locales';

export const LanguageContext = React.createContext();

"""

content = top_imports + content

# Also patch ProfileScreen
content = content.replace(
    "function ProfileScreen({ currentUser, onLogout, onBack }) {\n  return",
    "function ProfileScreen({ currentUser, onLogout, onBack }) {\n  const { t } = useContext(LanguageContext);\n  return"
)
content = content.replace(">Kembali ke Chat<", ">{t.profile.close}<")
content = content.replace(">Keluar<", ">{t.profile.logOut}<")

# Patch MoodTrackerScreen
content = content.replace(
    "function MoodTrackerScreen({ currentUser, onBack }) {\n  const [moods, setMoods] = useState([]);",
    "function MoodTrackerScreen({ currentUser, onBack }) {\n  const { t } = useContext(LanguageContext);\n  const [moods, setMoods] = useState([]);"
)

with open('src/App.jsx', 'w') as f:
    f.write(content)

