import re

with open('src/App.css', 'r') as f:
    css_content = f.read()

# Change variables
css_content = css_content.replace('--purple-main: #8472B3;', '--purple-main: #587058;')
css_content = css_content.replace('--purple-light: #F0EAF8;', '--purple-light: #e6ece6;')
css_content = css_content.replace('--purple-dark: #645496;', '--purple-dark: #3a4a3a;')
css_content = css_content.replace('--pink-accent: #E5A8D3;', '--pink-accent: #8b9d8b;')
css_content = css_content.replace('--pink-light: #FCE8F5;', '--pink-light: #f2f5f2;')

# Change overlay to dark
css_content = css_content.replace('background: rgba(255, 255, 255, 0.6);', 'background: rgba(0, 0, 0, 0.4);')

# Make text readable on dark background for hero and nav
text_white_css = """
.landing-screen {
  color: #fff;
}
.landing-nav .nav-links a {
  color: rgba(255, 255, 255, 0.85) !important;
}
.landing-nav .nav-links a:hover {
  color: #fff !important;
}
.landing-nav .logo {
  color: #fff !important;
}
.hero-content h1 {
  color: #fff !important;
}
.hero-content p {
  color: rgba(255, 255, 255, 0.9) !important;
}
.section-heading {
  color: #fff !important;
}
.nav-login-btn {
  color: #fff !important;
}
.lang-select {
  color: #fff !important;
}

/* Ensure cards keep dark text */
.glass-card, .tip-card {
  color: var(--text-dark);
}
"""

with open('src/App.css', 'w') as f:
    f.write(css_content + "\n" + text_white_css)

print("Colors fixed")
