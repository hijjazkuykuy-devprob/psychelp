import json
import re

with open('src/locales.js', 'r') as f:
    content = f.read()

# We will inject the new strings into the ID and EN objects.

id_injection = """
    sections: {
      about: {
        title: "Tentang Kami",
        desc: "PsycHelp adalah platform kesehatan mental AI yang didedikasikan untuk memberikan dukungan tanpa batas waktu. Kami percaya setiap orang berhak didengar kapan pun mereka membutuhkannya."
      },
      howItWorks: {
        title: "Cara Kerja",
        step1: "1. Daftar",
        step1Desc: "Buat akun gratismu dalam beberapa detik.",
        step2: "2. Ceritakan",
        step2Desc: "Ngobrol dengan Yaya, AI pendamping setiamu.",
        step3: "3. Berkembang",
        step3Desc: "Pantau suasana hatimu dan dapatkan wawasan."
      },
      team: {
        title: "Tim Kami",
        member1: "Yaya (AI Companion)",
        role1: "Pendengar Setia",
        member2: "Dr. Anya",
        role2: "Psikolog Klinis (Advisor)"
      },
      blog: {
        title: "Blog Terbaru",
        article1: "5 Cara Cepat Meredakan Stres di Kantor",
        article2: "Mengenal Perbedaan Sedih dan Depresi"
      }
    },
"""

en_injection = """
    sections: {
      about: {
        title: "About Us",
        desc: "PsycHelp is an AI mental health platform dedicated to providing 24/7 support. We believe everyone deserves to be heard whenever they need it."
      },
      howItWorks: {
        title: "How It Works",
        step1: "1. Sign Up",
        step1Desc: "Create your free account in seconds.",
        step2: "2. Share",
        step2Desc: "Chat with Yaya, your loyal AI companion.",
        step3: "3. Grow",
        step3Desc: "Track your mood and gain insights."
      },
      team: {
        title: "Our Team",
        member1: "Yaya (AI Companion)",
        role1: "Faithful Listener",
        member2: "Dr. Anya",
        role2: "Clinical Psychologist (Advisor)"
      },
      blog: {
        title: "Latest Blog",
        article1: "5 Quick Ways to Relieve Office Stress",
        article2: "Understanding the Difference Between Sadness and Depression"
      }
    },
"""

content = content.replace("hero: {", id_injection + "hero: {", 1)
# The second 'hero: {' is for EN
content = re.sub(r'(EN:\s*\{\s*)nav:', r'\1nav:', content) # Just locate EN
content = content.replace("hero: {", en_injection + "hero: {")
content = content.replace(id_injection + en_injection + "hero: {", id_injection + "hero: {") # Clean up if it replaced twice

# Let's do it safely:
with open('src/locales.js', 'r') as f:
    text = f.read()

parts = text.split('EN: {')
if len(parts) == 2:
    id_part = parts[0].replace('hero: {', id_injection + '    hero: {', 1)
    en_part = parts[1].replace('hero: {', en_injection + '    hero: {', 1)
    text = id_part + 'EN: {' + en_part

with open('src/locales.js', 'w') as f:
    f.write(text)

