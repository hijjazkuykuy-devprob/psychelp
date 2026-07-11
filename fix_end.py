import re

with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'r') as f:
    content = f.read()

# if it doesn't end with the wrapper, let's fix it
if 'return (' not in content.split('const renderView = () => {')[-1].split('</div>\n  );\n}')[-1]:
    # It means we need to append the closure
    # Let's replace the final `</div>\n  );\n}`
    
    # We will just replace the very last `</div>\n  );\n}` with the proper wrapper
    content = re.sub(
        r'</div>\n  \);\n}\n*$',
        r'</div>\n  );\n  };\n\n  return (\n    <LanguageContext.Provider value={{ language, setLanguage, t }}>\n      {renderView()}\n    </LanguageContext.Provider>\n  );\n}\n',
        content
    )

with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'w') as f:
    f.write(content)
