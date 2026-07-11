import os

css_append = """

/* Floating Button Animation */
@keyframes float-center {
  0% { transform: translateX(-50%) translateY(0px); }
  50% { transform: translateX(-50%) translateY(-10px); }
  100% { transform: translateX(-50%) translateY(0px); }
}

.floating-btn-container {
  animation: float-center 3s ease-in-out infinite;
}
"""

with open('src/App.css', 'a') as f:
    f.write(css_append)
