import os

css_append = """

/* Breathing Aura Animation */
@keyframes breathe {
  0% { transform: scale(1); opacity: 0.8; }
  50% { transform: scale(1.15); opacity: 1; }
  100% { transform: scale(1); opacity: 0.8; }
}

.qfs-aura-wrap {
  animation: breathe 4s ease-in-out infinite;
}
"""

with open('src/App.css', 'a') as f:
    f.write(css_append)
