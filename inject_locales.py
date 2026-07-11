import re

with open('src/locales.js', 'r') as f:
    content = f.read()

id_injection = """
    widgets: {
      moodTitle: "Cek Mood Hari Ini:",
      stats: ["🔒 100% Anonim", "🤖 Buka 24 Jam", "🧠 AI Cerdas"],
      quote: "Langkah kecil setiap hari membuat perbedaan besar. Kamu tidak sendirian.",
      quoteAuthor: "— PsycHelp",
      card1: "Konseling AI",
      card2: "Jurnal Harian",
      card3: "Relaksasi"
    },
"""

en_injection = """
    widgets: {
      moodTitle: "Quick Mood Check:",
      stats: ["🔒 100% Anonymous", "🤖 24/7 Support", "🧠 Smart AI"],
      quote: "Small steps every day make a big difference. You are not alone.",
      quoteAuthor: "— PsycHelp",
      card1: "AI Counseling",
      card2: "Daily Journal",
      card3: "Relaxation"
    },
"""

parts = content.split('EN: {')
if len(parts) == 2:
    id_part = parts[0].replace('sections: {', id_injection + '    sections: {', 1)
    en_part = parts[1].replace('sections: {', en_injection + '    sections: {', 1)
    content = id_part + 'EN: {' + en_part

with open('src/locales.js', 'w') as f:
    f.write(content)
