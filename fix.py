import re

with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'r') as f:
    content = f.read()

# 1. Add import React
if "import React" not in content:
    content = content.replace("import { useState", "import React, { useState")

# 2. Fix React.useState, React.useEffect, React.useRef -> useState, useEffect, useRef
content = content.replace("React.useState", "useState")
content = content.replace("React.useEffect", "useEffect")
content = content.replace("React.useRef", "useRef")

# 3. Fix setInputText -> setInput
content = content.replace("setInputText(", "setInput(")
content = content.replace("inputText.trim", "input.trim")
content = content.replace("inputText", "input")

# 4. Inject toggleListening into the send button area
# The existing code has:
# <div className="input-actions">
#   <button className="send-btn" onClick={() => sendMessage()}
#     disabled={!input.trim() || isLoading} id="send-btn">
#     <svg...
mic_btn = """        <div className="input-actions">
          <button onClick={toggleListening} style={{ background: 'none', border: 'none', fontSize: '20px', cursor: 'pointer', color: isListening ? 'red' : 'var(--text-gray)' }}>
            🎙️
          </button>
          <button className="send-btn" onClick={() => sendMessage()}"""
content = re.sub(
    r'        <div className="input-actions">\s*<button className="send-btn" onClick=\{\(\) => sendMessage\(\)\}',
    mic_btn,
    content
)

# 5. Fix unused `err` variables
content = re.sub(r'catch \(err\)', 'catch (error)', content)
content = re.sub(r'catch \(e\)', 'catch (error)', content)

with open('/Users/mac/Documents/Tugas Semester 4/psychelp/src/App.jsx', 'w') as f:
    f.write(content)

print("App.jsx fixed")
