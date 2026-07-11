import re

with open('src/locales.js', 'r') as f:
    content = f.read()

# Add 'home: "Beranda"' and 'home: "Home"' to locales
content = content.replace(
    'about: "Tentang kami",',
    'home: "Beranda",\n      about: "Tentang kami",'
)
content = content.replace(
    'about: "About us",',
    'home: "Home",\n      about: "About us",'
)

with open('src/locales.js', 'w') as f:
    f.write(content)

with open('src/App.jsx', 'r') as f:
    app_content = f.read()

# Add Home link to the navbar
old_nav_links = """        <ul className="nav-links">
          <li><a href="#about" onClick={(e) => { e.preventDefault(); setCurrentTab('about'); }}>{t.nav.about}</a></li>"""

new_nav_links = """        <ul className="nav-links">
          <li><a href="#home" onClick={(e) => { e.preventDefault(); setCurrentTab('home'); }}>{t.nav.home}</a></li>
          <li><a href="#about" onClick={(e) => { e.preventDefault(); setCurrentTab('about'); }}>{t.nav.about}</a></li>"""

app_content = app_content.replace(old_nav_links, new_nav_links)

with open('src/App.jsx', 'w') as f:
    f.write(app_content)

