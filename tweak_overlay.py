import re

with open('src/App.css', 'r') as f:
    css_content = f.read()

overlay_css = """
.landing-screen {
  height: 100vh; width: 100vw; display: flex; flex-direction: column;
  background: url('/hero-illustration.jpg') center/cover no-repeat fixed; position: relative; overflow-y: auto; overflow-x: hidden;
}
.landing-screen::before {
  content: ''; position: absolute; inset: 0; background: rgba(255, 255, 255, 0.6); z-index: 0; pointer-events: none;
}
"""

css_content = re.sub(
    r'\.landing-screen \{[\s\S]*?\}',
    overlay_css.strip(),
    css_content
)

with open('src/App.css', 'w') as f:
    f.write(css_content)

print("Added overlay")
