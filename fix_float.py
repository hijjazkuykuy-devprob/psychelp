import os

css_append = """
@keyframes float-up-down {
  0% { transform: translateY(0px); }
  50% { transform: translateY(-10px); }
  100% { transform: translateY(0px); }
}

.floating-btn-container button {
  animation: float-up-down 4s ease-in-out infinite 1s !important;
}
"""

with open('src/App.css', 'a') as f:
    f.write(css_append)
