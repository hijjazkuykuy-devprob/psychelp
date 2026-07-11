const express = require('express');
const cors = require('cors');
const sqlite3 = require('sqlite3').verbose();
const path = require('path');

const app = express();
app.use(cors());
app.use(express.json());

// Initialize SQLite database
const dbPath = path.resolve(__dirname, 'database.sqlite');
const db = new sqlite3.Database(dbPath, (err) => {
  if (err) {
    console.error('Error opening database', err.message);
  } else {
    console.log('Connected to the SQLite database.');
    // Create tables
    db.run(`CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      email TEXT UNIQUE,
      username TEXT UNIQUE,
      password TEXT
    )`);
    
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
  }
});

// Endpoint: Register
app.post('/api/register', (req, res) => {
  const { email, username, password } = req.body;
  if (!email || !username || !password) return res.status(400).json({ error: 'Email, username, and password are required' });

  db.run('INSERT INTO users (email, username, password) VALUES (?, ?, ?)', [email, username, password], function(err) {
    if (err) {
      if (err.message.includes('UNIQUE')) {
        return res.status(400).json({ error: 'Email atau Username sudah terdaftar' });
      }
      return res.status(500).json({ error: err.message });
    }
    res.json({ success: true, message: 'User registered successfully' });
  });
});

// Endpoint: Login
app.post('/api/login', (req, res) => {
  const { identifier, password } = req.body; // identifier can be email or username
  db.get('SELECT * FROM users WHERE (username = ? OR email = ?) AND password = ?', [identifier, identifier, password], (err, row) => {
    if (err) return res.status(500).json({ error: err.message });
    if (!row) return res.status(401).json({ error: 'Email/Username atau password salah' });
    res.json({ success: true, username: row.username, email: row.email });
  });
});

// Endpoint: Save Message
app.post('/api/messages', (req, res) => {
  const { username, role, text, time } = req.body;
  db.run('INSERT INTO messages (username, role, text, time) VALUES (?, ?, ?, ?)', 
    [username, role, text, time], 
    function(err) {
      if (err) return res.status(500).json({ error: err.message });
      res.json({ success: true, messageId: this.lastID });
  });
});

// Endpoint: Get Messages
app.get('/api/messages/:username', (req, res) => {
  const username = req.params.username;
  db.all('SELECT * FROM messages WHERE username = ? ORDER BY id ASC', [username], (err, rows) => {
    if (err) return res.status(500).json({ error: err.message });
    res.json(rows);
  });
});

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
app.listen(PORT, () => {
  console.log(`Backend server running on http://localhost:${PORT}`);
});
