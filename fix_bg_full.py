import re

with open('src/App.css', 'r') as f:
    css_content = f.read()

# Remove background: white from health-tips-section
css_content = re.sub(
    r'\.health-tips-section \{[\s\S]*?\}',
    '.health-tips-section {\n  padding: 60px 60px;\n  background: transparent;\n  z-index: 10;\n  position: relative;\n  border-top: 1px solid rgba(132, 114, 179, 0.15);\n}',
    css_content
)

# Remove the white gradient overlay entirely to let the full image shine
css_content = re.sub(
    r'\.landing-screen::before \{[\s\S]*?\}',
    '',
    css_content
)

# Also ensure body or #root doesn't clip anything, though landing-screen is the main container.
with open('src/App.css', 'w') as f:
    f.write(css_content)

print("Fixed health tips bg and overlay")
