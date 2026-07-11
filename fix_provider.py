import re

with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'r') as f:
    content = f.read()

# Remove the broken provider wrapping the chat view
content = content.replace("<LanguageContext.Provider value={{ language, setLanguage, t }}>\n    <div", "<div")

# Find the start of the routing block
start_marker = "// ── LANDING VIEW ────────────────────────────────────────"
if start_marker in content:
    parts = content.split(start_marker)
    top_part = parts[0]
    routing_part = parts[1]
    
    # We need to wrap the routing part
    # First, replace all early returns with a variable assignment
    
    new_routing = """
  const renderView = () => {
""" + routing_part
    
    # replace the very end where it closes
    new_routing = new_routing.replace(
        "</div>\n    </LanguageContext.Provider>\n  );\n}",
        "</div>\n  );\n  };\n\n  return (\n    <LanguageContext.Provider value={{ language, setLanguage, t }}>\n      {renderView()}\n    </LanguageContext.Provider>\n  );\n}"
    )
    
    with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'w') as f:
        f.write(top_part + start_marker + new_routing)
