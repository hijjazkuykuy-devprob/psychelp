import re

# Update App.jsx
with open('src/App.jsx', 'r') as f:
    app_content = f.read()

# Remove the img tag from hero-visuals
app_content = re.sub(
    r'<div className="hero-visuals">\s*<img src="/hero-illustration\.jpg".*?/>\s*</div>',
    '<div className="hero-visuals">\n        </div>',
    app_content
)

with open('src/App.jsx', 'w') as f:
    f.write(app_content)

# Update App.css
with open('src/App.css', 'r') as f:
    css_content = f.read()

# Add background to landing-screen
css_mod = """
/* ── LANDING SCREEN ───────────────────────────────────────── */
.landing-screen {
  height: 100vh; width: 100vw; display: flex; flex-direction: column;
  background: url('/hero-illustration.jpg') center/cover no-repeat fixed; position: relative; overflow-y: auto; overflow-x: hidden;
}
.landing-screen::before {
  content: ''; position: absolute; inset: 0; background: linear-gradient(90deg, rgba(253,253,253,0.95) 0%, rgba(253,253,253,0.6) 50%, rgba(253,253,253,0.3) 100%); z-index: 0; pointer-events: none;
}
"""

css_content = re.sub(
    r'/\* ── LANDING SCREEN ───────────────────────────────────────── \*/\n\.landing-screen \{[\s\S]*?\}',
    css_mod.strip(),
    css_content
)

with open('src/App.css', 'w') as f:
    f.write(css_content)

print("Updated background")
