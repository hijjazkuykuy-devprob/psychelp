import re

with open('server.js', 'r') as f:
    content = f.read()

# Add moods table
table_sql = """
    db.run(`CREATE TABLE IF NOT EXISTS messages (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      username TEXT,
      role TEXT,
      text TEXT,
      time TEXT
    )`);
    
    db.run(`CREATE TABLE IF NOT EXISTS moods (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      username TEXT,
      date TEXT,
      emoji TEXT,
      note TEXT
    )`);
"""
content = re.sub(
    r"    db\.run\(`CREATE TABLE IF NOT EXISTS messages \([\s\S]*?\)`\);",
    table_sql.strip(),
    content
)

# Add mood endpoints
mood_endpoints = """
// Endpoint: Save Mood
app.post('/api/mood', (req, res) => {
  const { username, date, emoji, note } = req.body;
  db.run('INSERT INTO moods (username, date, emoji, note) VALUES (?, ?, ?, ?)', 
    [username, date, emoji, note], 
    function(err) {
      if (err) return res.status(500).json({ error: err.message });
      res.json({ success: true, moodId: this.lastID });
  });
});

// Endpoint: Get Moods
app.get('/api/mood/:username', (req, res) => {
  const username = req.params.username;
  db.all('SELECT * FROM moods WHERE username = ? ORDER BY id DESC', [username], (err, rows) => {
    if (err) return res.status(500).json({ error: err.message });
    res.json(rows);
  });
});

const PORT = 3001;
"""
content = re.sub(
    r"const PORT = 3001;",
    mood_endpoints.strip(),
    content
)

with open('server.js', 'w') as f:
    f.write(content)

print("Server.js updated")
