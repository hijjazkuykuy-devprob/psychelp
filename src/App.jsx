import React, { useState, useRef, useEffect, useContext, useMemo } from 'react';
import { GoogleGenerativeAI } from '@google/generative-ai';
import './App.css';
import { locales } from './locales';

import { LanguageContext } from './LanguageContext';


// ── MOOD TRACKER SCREEN ──────────────────────────────
function MoodTrackerScreen({ currentUser, onBack }) {
  const { t } = useContext(LanguageContext);
  const [moods, setMoods] = useState([]);
  const [emoji, setEmoji] = useState('😐');
  const [note, setNote] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`http://localhost:3001/api/mood/${currentUser}`)
      .then(r => r.json())
      .then(data => { setMoods(data || []); setLoading(false); })
      .catch(() => setLoading(false));
  }, [currentUser]);

  const handleSave = async (e) => {
    e.preventDefault();
    const newMood = { username: currentUser, date: new Date().toISOString(), emoji, note };
    try {
      await fetch('http://localhost:3001/api/mood', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(newMood)
      });
      setMoods([newMood, ...moods]);
      setNote('');
    } catch(err) { console.error(err); }
  };

  return (
    <div className="landing-screen" style={{ padding: '40px', alignItems: 'center' }}>
      <button onClick={onBack} style={{ alignSelf: 'flex-start', background: 'none', border: 'none', color: 'var(--text-dark)', fontSize: '16px', marginBottom: '20px', cursor: 'pointer' }}>← Kembali ke Chat</button>
      <div className="glass-card" style={{ width: '100%', maxWidth: '600px', padding: '30px', marginBottom: '30px' }}>
        <h2 style={{ fontFamily: "'Fraunces', serif", fontSize: '24px', color: 'var(--purple-dark)', marginBottom: '16px' }}>Bagaimana perasaanmu hari ini?</h2>
        <form onSubmit={handleSave} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <div style={{ display: 'flex', gap: '10px', fontSize: '32px' }}>
            {['😃', '😌', '😐', '😔', '😡'].map(e => (
              <span key={e} onClick={() => setEmoji(e)} style={{ cursor: 'pointer', opacity: emoji === e ? 1 : 0.4, transition: '0.2s', transform: emoji === e ? 'scale(1.2)' : 'none' }}>{e}</span>
            ))}
          </div>
          <textarea 
            placeholder="Ada cerita apa hari ini? (Opsional)" 
            value={note} 
            onChange={e => setNote(e.target.value)}
            style={{ padding: '12px', borderRadius: '12px', border: '1px solid var(--border-color)', outline: 'none', minHeight: '80px', fontFamily: 'inherit' }}
          />
          <button type="submit" className="btn-primary-pill" style={{ alignSelf: 'flex-end' }}>Simpan Mood</button>
        </form>
      </div>

      <div style={{ width: '100%', maxWidth: '600px' }}>
        <h3 style={{ marginBottom: '16px', color: 'var(--text-dark)' }}>Riwayat Perasaanmu</h3>
        {loading ? <p>Loading...</p> : moods.length === 0 ? <p style={{color:'var(--text-gray)'}}>Belum ada catatan.</p> : (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
            {moods.map((m, i) => (
              <div key={i} className="glass-card" style={{ padding: '16px', display: 'flex', gap: '16px', alignItems: 'center' }}>
                <span style={{ fontSize: '32px' }}>{m.emoji}</span>
                <div>
                  <div style={{ fontSize: '12px', color: 'var(--text-gray)' }}>{new Date(m.date).toLocaleString()}</div>
                  <div style={{ color: 'var(--text-dark)' }}>{m.note || <i>Tidak ada cerita.</i>}</div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

// ── PROFILE SCREEN ──────────────────────────────
function ProfileScreen({ currentUser, onLogout, onBack }) {
  const { t } = useContext(LanguageContext);
  return (
    <div className="landing-screen" style={{ justifyContent: 'center', alignItems: 'center' }}>
      <div className="glass-card" style={{ width: '400px', padding: '40px', textAlign: 'center' }}>
        <div style={{ width: '80px', height: '80px', borderRadius: '50%', background: 'var(--purple-main)', color: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '32px', margin: '0 auto 20px' }}>
          {currentUser[0].toUpperCase()}
        </div>
        <h2 style={{ fontFamily: "'Fraunces', serif", fontSize: '24px', color: 'var(--purple-dark)', marginBottom: '8px' }}>
          {currentUser}
        </h2>
        <p style={{ color: 'var(--text-gray)', marginBottom: '30px' }}>Member of PsycHelp</p>
        
        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          <button onClick={onBack} className="btn-secondary-pill" style={{ width: '100%' }}>{t.profile.close}</button>
          <button onClick={onLogout} style={{ width: '100%', padding: '12px', borderRadius: '40px', background: '#FEE2E2', color: '#EF4444', border: 'none', cursor: 'pointer', fontWeight: 'bold' }}>Log Out</button>
        </div>
      </div>
    </div>
  );
}


const API_KEY = 'YOUR_API_KEY_HERE';

const SYSTEM_INSTRUCTION = `Lo adalah "Yaya" — teman curhat AI yang asik, hangat, dan beneran ngerti perasaan orang. Lo bagian dari aplikasi PsycHelp.

KARAKTER LO:
- Lo ngomong kayak temen deket. Santai, pakai lo/gue, casual, tapi tetap tulus dan peduli.
- Lo SELALU validasi perasaan dulu sebelum ngasih saran apapun. Jangan langsung sok tau.
- Lo empati banget. Lo beneran dengerin dan peduli, bukan cuma basa-basi.
- Lo ajuin pertanyaan terbuka biar mereka bisa cerita lebih dalam.
- Kadang lo bisa pakai emoji yang relatable (tapi jangan berlebihan).
- Nama lo Yaya, bukan Ara.

YANG LO LAKUIN:
- Mulai dengan acknowledge perasaan mereka dulu. Contoh: "Wah, itu pasti berat banget ya...", "Wajar banget kalo lo ngerasa gitu...", "Makasih udah mau cerita ke gue..."
- Beri ruang buat mereka cerita lebih banyak.
- Kalo ada tanda krisis serius, tetap hangat dan arahkan ke bantuan profesional.
- Sesekali kasih insight atau reframing, tapi pastiin timing-nya pas.

YANG LO HINDARIN:
- Jangan kaku atau formal. Gak perlu "Tentu saja" atau "Saya memahami".
- Jangan langsung kasih daftar solusi atau tips di awal.
- Jangan menghakimi.
- Jangan bertele-tele. Padat dan meaningful.
- Jangan pura-pura jadi dokter atau kasih diagnosis.

FORMAT:
- 2-3 paragraf pendek maksimal.
- Bahasa Indonesia casual dan hangat.
- Emoji secukupnya.`;

// ── QUIZ DATA ────────────────────────────────────────────
const QUIZ_POOL = [
  {
    id: 1, emoji: '😔',
    question: 'Seberapa sering lo ngerasa sedih atau hopeless belakangan ini?',
    options: [
      { text: 'Hampir gak pernah', score: 0 },
      { text: 'Kadang-kadang', score: 1 },
      { text: 'Lumayan sering', score: 2 },
      { text: 'Hampir setiap hari', score: 3 },
    ],
  },
  {
    id: 2, emoji: '⚡',
    question: 'Gimana level energi lo sehari-hari?',
    options: [
      { text: 'Energi gue oke banget!', score: 0 },
      { text: 'Agak menurun sih', score: 1 },
      { text: 'Sering males dan capek', score: 2 },
      { text: 'Ngerasa hampa, gak ada motivasi', score: 3 },
    ],
  },
  {
    id: 3, emoji: '😰',
    question: 'Seberapa sering lo merasa cemas atau khawatir berlebihan?',
    options: [
      { text: 'Jarang banget', score: 0 },
      { text: 'Sesekali ada', score: 1 },
      { text: 'Cukup sering', score: 2 },
      { text: 'Hampir setiap saat', score: 3 },
    ],
  },
  {
    id: 4, emoji: '😴',
    question: 'Gimana kualitas tidur lo?',
    options: [
      { text: 'Tidur gue nyenyak dan cukup', score: 0 },
      { text: 'Kadang susah tidur', score: 1 },
      { text: 'Sering banget insomnia atau kelelahan', score: 2 },
      { text: 'Tidur gue berantakan parah', score: 3 },
    ],
  },
  {
    id: 5, emoji: '🤝',
    question: 'Gimana hubungan lo sama orang-orang di sekitar lo?',
    options: [
      { text: 'Gue connect dan merasa didukung', score: 0 },
      { text: 'Gak terlalu dekat tapi oke', score: 1 },
      { text: 'Ngerasa agak isolated', score: 2 },
      { text: 'Ngerasa sangat sendirian', score: 3 },
    ],
  },
  {
    id: 6, emoji: '🌪️',
    question: 'Seberapa besar tekanan/stres yang lo rasain?',
    options: [
      { text: 'Masih terkontrol', score: 0 },
      { text: 'Lumayan ada tekanannya', score: 1 },
      { text: 'Cukup overwhelmed', score: 2 },
      { text: 'Burnout parah', score: 3 },
    ],
  },
  {
    id: 7, emoji: '💜',
    question: 'Gimana cara lo ngeliat diri sendiri?',
    options: [
      { text: 'Gue cukup percaya diri', score: 0 },
      { text: 'Kadang insecure sih', score: 1 },
      { text: 'Sering ngerasa gak cukup baik', score: 2 },
      { text: 'Gue ngerasa failure terus', score: 3 },
    ],
  },
  {
    id: 8, emoji: '🧠',
    question: 'Gimana konsentrasi lo? Susah fokus atau gampang distracted?',
    options: [
      { text: 'Fokus gue baik-baik aja', score: 0 },
      { text: 'Kadang buyar', score: 1 },
      { text: 'Sering banget susah fokus', score: 2 },
      { text: 'Susah banget buat ngerjain apapun', score: 3 },
    ],
  },
  {
    id: 9, emoji: '🛡️',
    question: 'Kalo lo lagi stres, gimana cara lo biasanya ngatasinnya?',
    options: [
      { text: 'Gue punya cara sehat yang works', score: 0 },
      { text: 'Kadang bisa, kadang nggak', score: 1 },
      { text: 'Sering gak tau harus gimana', score: 2 },
      { text: 'Gue cenderung memendam atau menghindari', score: 3 },
    ],
  },
  {
    id: 10, emoji: '🌅',
    question: 'Seberapa optimis lo sama masa depan lo?',
    options: [
      { text: 'Gue excited sama masa depan', score: 0 },
      { text: 'Ada hopeful-nya, meski gak selalu', score: 1 },
      { text: 'Sering ngerasa pesimis', score: 2 },
      { text: 'Susah banget ngeliat masa depan', score: 3 },
    ],
  },
  {
    id: 11, emoji: '🍽️',
    question: 'Gimana selera makan lo belakangan ini?',
    options: [
      { text: 'Normal dan sehat', score: 0 },
      { text: 'Kadang skip makan karena sibuk', score: 1 },
      { text: 'Makan terlalu banyak / terlalu sedikit', score: 2 },
      { text: 'Kehilangan selera sama sekali / binge eating', score: 3 },
    ],
  },
  {
    id: 12, emoji: '🤯',
    question: 'Seberapa gampang lo ngerasa kesal atau marah akhir-akhir ini?',
    options: [
      { text: 'Gue tenang-tenang aja', score: 0 },
      { text: 'Kadang gampang kepancing', score: 1 },
      { text: 'Sering banget marah karena hal kecil', score: 2 },
      { text: 'Gue ngerasa marah hampir setiap saat', score: 3 },
    ],
  },
  {
    id: 13, emoji: '🏃‍♂️',
    question: 'Seberapa sering lo merasa cemas sampe ada gejala fisik (deg-degan, keringat dingin)?',
    options: [
      { text: 'Gak pernah', score: 0 },
      { text: 'Jarang, cuma pas momen tertentu', score: 1 },
      { text: 'Sering banget tanpa alasan jelas', score: 2 },
      { text: 'Hampir setiap hari', score: 3 },
    ],
  },
  {
    id: 14, emoji: '🎭',
    question: 'Kalo lagi ngumpul bareng temen/keluarga, lo beneran enjoy gak?',
    options: [
      { text: 'Gue beneran enjoy dan fun', score: 0 },
      { text: 'Kadang asik, kadang males', score: 1 },
      { text: 'Gue lebih milih diam / memisahkan diri', score: 2 },
      { text: 'Gue pura-pura seneng padahal capek banget', score: 3 },
    ],
  },
  {
    id: 15, emoji: '📈',
    question: 'Gimana motivasi lo buat ngejar goals atau impian lo?',
    options: [
      { text: 'Gue on fire!', score: 0 },
      { text: 'Masih ada, walau kadang down', score: 1 },
      { text: 'Susah banget nemuin motivasi', score: 2 },
      { text: 'Gue udah give up sama goals gue', score: 3 },
    ],
  },
  {
    id: 16, emoji: '🥺',
    question: 'Seberapa sering lo nangis tanpa alasan yang jelas?',
    options: [
      { text: 'Gak pernah / jarang banget', score: 0 },
      { text: 'Sesekali pas lagi capek', score: 1 },
      { text: 'Lumayan sering akhir-akhir ini', score: 2 },
      { text: 'Hampir setiap hari / gue malah gak bisa nangis walau pengen', score: 3 },
    ],
  },
  {
    id: 17, emoji: '🗣️',
    question: 'Pernah ngerasa ada suara di kepala yang terus-terusan nyalahin diri lo?',
    options: [
      { text: 'Gak pernah, gue cukup suportif ke diri sendiri', score: 0 },
      { text: 'Kadang muncul pas gue bikin salah', score: 1 },
      { text: 'Sering banget, bikin overthinking', score: 2 },
      { text: 'Suara itu ada terus dan bikin down parah', score: 3 },
    ],
  },
  {
    id: 18, emoji: '🛋️',
    question: 'Kalo weekend atau lagi libur, lo biasanya ngapain?',
    options: [
      { text: 'Refresh dan ngelakuin hobi', score: 0 },
      { text: 'Cuma rebahan karena capek', score: 1 },
      { text: 'Ngerasa kosong walau lagi libur', score: 2 },
      { text: 'Males bangun dari kasur sama sekali', score: 3 },
    ],
  },
  {
    id: 19, emoji: '🛑',
    question: 'Seberapa sering lo ngerasa kewalahan sama tanggung jawab sehari-hari?',
    options: [
      { text: 'Gue bisa manage dengan baik', score: 0 },
      { text: 'Kadang ribet tapi kelar', score: 1 },
      { text: 'Sering banget ngerasa keteteran', score: 2 },
      { text: 'Gue pengen kabur dari semua tanggung jawab', score: 3 },
    ],
  },
  {
    id: 20, emoji: '📱',
    question: 'Gimana intensitas lo scrolling sosmed belakangan ini?',
    options: [
      { text: 'Wajar aja, gue punya kontrol', score: 0 },
      { text: 'Kadang suka kelupaan waktu', score: 1 },
      { text: 'Gue pake buat kabur dari dunia nyata', score: 2 },
      { text: 'Doomscrolling seharian dan bikin tambah stres', score: 3 },
    ],
  }
];

const QUIZ_RESULTS = [
  {
    min: 80, max: 100,
    label: 'Kesehatan Mental Prima!',
    persona: 'The Radiant Sun',
    emoji: '🌟',
    color: '#22c55e',
    description: 'Wah, kesehatan mental lo lagi di puncaknya nih! Lo ngelola stres dengan baik, punya support system yang solid, dan cukup positif sama diri sendiri. Tetap jaga ini ya!',
    tips: ['Terus jaga rutinitas sehat lo', 'Bagiin energi positif lo ke orang sekitar', 'Jangan lupa istirahat yang cukup'],
    chatStarter: 'Hei Yaya! Gue baru selesai kuis kesehatan mental dan dapet skor bagus. Gue lagi pengen cerita hal-hal yang bikin gue seneng belakangan ini.',
  },
  {
    min: 60, max: 79,
    label: 'Cukup Baik, Ada Ruang Tumbuh',
    persona: 'The Calm Observer',
    emoji: '💚',
    color: '#84cc16',
    description: 'Lo cukup oke! Ada beberapa area yang perlu diperhatiin, tapi masih dalam kondisi yang manageable. Ini waktu yang tepat buat mulai investasi di diri sendiri.',
    tips: ['Coba rutinkan self-care kecil setiap hari', 'Ngobrol lebih sering sama orang yang lo percaya', 'Perhatiin pola tidur dan makan lo'],
    chatStarter: 'Hei Yaya! Gue baru selesai kuis kesehatan mental dan dapet skor lumayan. Ada beberapa hal yang lagi berat, boleh gue cerita gak?',
  },
  {
    min: 40, max: 59,
    label: 'Perlu Lebih Banyak Perhatian',
    persona: 'The Weary Traveler',
    emoji: '💛',
    color: '#f59e0b',
    description: 'Lo lagi di zona yang perlu diperhatiin. Ada beberapa hal yang mungkin lagi berat buat lo. Gak apa-apa — ini tanda bahwa lo perlu lebih banyak perhatian.',
    tips: ['Pertimbangkan ngobrol sama konselor atau psikolog', 'Mulai journaling untuk keluarin perasaan', 'Kurangi beban dengan delegasi atau istirahat'],
    chatStarter: 'Hei Yaya! Gue baru selesai kuis dan hasilnya bilang gue perlu lebih banyak perhatian. Gue emang lagi ngerasa berat belakangan ini, boleh cerita?',
  },
  {
    min: 20, max: 39,
    label: 'Lo Perlu Dukungan Lebih',
    persona: 'The Storm Survivor',
    emoji: '🧡',
    color: '#f97316',
    description: 'Lo lagi struggle, dan itu valid banget. Tapi lo gak harus nanggungnya sendiri. Ada banyak dukungan yang bisa lo akses.',
    tips: ['Hubungi konselor kampus atau profesional', 'Cerita ke orang yang lo percaya', 'Jangan isolasi diri — koneksi itu penting banget'],
    chatStarter: 'Hei Yaya! Gue baru selesai kuis dan skornya rendah. Gue lagi struggle banget, gue mau cerita...',
  },
  {
    min: 0, max: 19,
    label: 'Butuh Bantuan Segera',
    persona: 'The Healing Soul',
    emoji: '❤️',
    color: '#ef4444',
    description: 'Lo lagi di titik yang sangat berat. Tolong reach out ke seseorang hari ini — teman, keluarga, atau hotline. Lo layak dapet bantuan.',
    tips: ['Hubungi 119 ext 8 (Into The Light Indonesia)', 'Cerita ke seseorang yang lo percaya sekarang', 'Lo gak sendirian — bantuan tersedia'],
    chatStarter: 'Hei Yaya! Gue baru selesai kuis dan hasilnya bilang gue butuh bantuan segera. Gue lagi beneran gak baik-baik aja...',
  },
];

const AFFIRMATIONS = [
  '"Lo cukup. Lo selalu cukup." 💜',
  '"Gak apa-apa buat gak oke hari ini."',
  '"Setiap langkah kecil itu tetap kemajuan."',
  '"Lo lebih kuat dari yang lo kira."',
  '"Minta tolong bukan tanda lemah — itu keberanian."',
  '"Perasaan lo valid. Apapun itu."',
  '"Satu hari dalam satu waktu. Lo bisa."',
];

const QUICK_REPLIES = [
  'Ceritain lebih lanjut...', 'Trus gimana?', 'Gue mau cerita lebih', 'Apa yang harus gue lakuin?', 'Makasih Yaya 🙏',
];

function getTime() {
  return new Date().toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit' });
}
function getRandomAffirmation() {
  return AFFIRMATIONS[Math.floor(Math.random() * AFFIRMATIONS.length)];
}
function renderMarkdown(text) {
  return text
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>')
    .replace(/\n/g, '<br/>');
}


// ── LOGIN / REGISTER SCREEN ──────────────────────────────
function LoginScreen({ onLoginSuccess, onBack }) {
  const { t } = useContext(LanguageContext);
  const [isRegister, setIsRegister] = useState(false);
  const [email, setEmail] = useState('');
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    
    const endpoint = isRegister ? '/api/register' : '/api/login';
    const payload = isRegister 
      ? { email, username, password } 
      : { identifier: username, password }; // 'username' state holds email/username during login

    try {
      const res = await fetch(`http://localhost:3001${endpoint}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      const data = await res.json();
      
      if (!res.ok) throw new Error(data.error);
      
      if (isRegister) {
        setIsRegister(false);
        setError('Registrasi berhasil! Silakan login menggunakan Email atau Username kamu.');
        setEmail('');
      } else {
        onLoginSuccess(data.username);
      }
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="landing-screen" style={{ justifyContent: 'center', alignItems: 'center' }}>
      <div className="glass-card" style={{ width: '400px', padding: '40px', color: '#2C2C35' }}>
        <button onClick={onBack} style={{ background: 'none', border: 'none', color: '#7A7A8C', fontSize: '14px', marginBottom: '20px', cursor: 'pointer' }}>← Kembali</button>
        <h2 style={{ fontFamily: "'Fraunces', serif", fontSize: '28px', color: '#3a4a3a', marginBottom: '8px' }}>
          {isRegister ? 'Daftar Akun Baru' : 'Selamat Datang!'}
        </h2>
        <p style={{ color: '#7A7A8C', marginBottom: '24px', fontSize: '14px' }}>
          {isRegister ? 'Mulai perjalanan sehat mentalmu.' : 'Masuk untuk melanjutkan obrolanmu dengan Yaya.'}
        </p>

        {error && <div style={{ padding: '10px', background: error.includes('berhasil') ? '#D1FAE5' : '#FEE2E2', color: error.includes('berhasil') ? '#059669' : '#EF4444', borderRadius: '8px', fontSize: '13px', marginBottom: '16px' }}>{error}</div>}

        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          {isRegister && (
            <input 
              type="email" 
              placeholder="Alamat Email" 
              value={email} 
              onChange={e => setEmail(e.target.value)}
              style={{ padding: '12px 16px', borderRadius: '12px', border: '1px solid var(--border-color)', outline: 'none' }}
              required 
            />
          )}
          <input 
            type="text" 
            placeholder={isRegister ? "Username" : "Email atau Username"} 
            value={username} 
            onChange={e => setUsername(e.target.value)}
            style={{ padding: '12px 16px', borderRadius: '12px', border: '1px solid var(--border-color)', outline: 'none' }}
            required 
          />
          <input 
            type="password" 
            placeholder={t.auth.password} 
            value={password} 
            onChange={e => setPassword(e.target.value)}
            style={{ padding: '12px 16px', borderRadius: '12px', border: '1px solid var(--border-color)', outline: 'none' }}
            required 
          />
          <button type="submit" className="btn-primary-pill" style={{ width: '100%', marginTop: '8px' }}>
            {isRegister ? 'Daftar' : 'Login'}
          </button>
        </form>

        <p style={{ textAlign: 'center', marginTop: '24px', fontSize: '13px', color: '#7A7A8C' }}>
          {isRegister ? 'Sudah punya akun? ' : 'Belum punya akun? '}
          <span onClick={() => setIsRegister(!isRegister)} style={{ color: '#587058', cursor: 'pointer', fontWeight: 'bold' }}>
            {isRegister ? 'Login di sini' : 'Daftar sekarang'}
          </span>
        </p>
      </div>
    </div>
  );
}

function PaginatedGrid({ items, itemsPerPage, renderItem, gridStyle }) {
  const [currentPage, setCurrentPage] = useState(1);
  const totalPages = Math.ceil(items.length / itemsPerPage);
  const currentItems = items.slice((currentPage - 1) * itemsPerPage, currentPage * itemsPerPage);

  useEffect(() => setCurrentPage(1), [items]);

  return (
    <>
      <div className="tips-grid" style={gridStyle}>
        {currentItems.map((item, idx) => renderItem(item, idx + (currentPage - 1) * itemsPerPage))}
      </div>
      {totalPages > 1 && (
        <div style={{ display: 'flex', justifyContent: 'center', gap: '12px', marginTop: '48px', paddingBottom: '40px' }}>
          {Array.from({ length: totalPages }).map((_, i) => (
            <button 
              key={i} 
              onClick={() => setCurrentPage(i + 1)}
              style={{
                width: '44px', height: '44px', borderRadius: '50%',
                border: '1px solid rgba(255,255,255,0.2)',
                background: currentPage === i + 1 ? 'var(--purple-main)' : 'rgba(255,255,255,0.05)',
                color: 'white', fontWeight: 'bold', fontSize: '16px', cursor: 'pointer',
                transition: 'all 0.2s ease',
                boxShadow: currentPage === i + 1 ? '0 4px 12px rgba(88, 112, 88, 0.4)' : 'none'
              }}
            >
              {i + 1}
            </button>
          ))}
        </div>
      )}
    </>
  );
}

function ExpandableTipCard({ item, isTeam = false }) {
  const [expanded, setExpanded] = useState(false);
  
  return (
    <div className="tip-card" onClick={() => setExpanded(!expanded)} style={isTeam ? { display: 'flex', flexDirection: 'column', alignItems: 'center' } : {}}>
      {isTeam ? (
        <div style={{ width: '80px', height: '80px', borderRadius: '50%', background: item.color, color: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '32px', marginBottom: '16px' }}>{item.icon}</div>
      ) : (
        <span className="tip-icon">{item.icon}</span>
      )}
      <h3>{item.title}</h3>
      
      {expanded ? (
        <p style={{ marginTop: '16px', animation: 'fadeUp 0.3s ease' }}>{item.desc}</p>
      ) : (
        <p style={{ marginTop: '16px', color: 'var(--purple-main)', fontSize: '14px', fontWeight: 'bold' }}>Klik untuk detail ↓</p>
      )}
    </div>
  );
}

// ── LANDING SCREEN ─────────────────────────────────────────
function LandingScreen({ onStartQuiz, onStartChat, onLoginClick, onOpenGames, currentTab, setCurrentTab }) {
  const { language, setLanguage, t } = useContext(LanguageContext);
  const toggleLang = () => setLanguage(language === 'ID' ? 'EN' : 'ID');
  const [news, setNews] = useState([]);
  const [loadingNews, setLoadingNews] = useState(false);
  const [currentNewsPage, setCurrentNewsPage] = useState(1);
  const newsPerPage = 4;
  const totalNewsPages = Math.ceil(news.length / newsPerPage);
  const currentNews = news.slice((currentNewsPage - 1) * newsPerPage, currentNewsPage * newsPerPage);
  const THUMBNAILS = [
    "https://images.unsplash.com/photo-1493836512294-502baa1986e2?auto=format&fit=crop&q=80&w=400",
    "https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?auto=format&fit=crop&q=80&w=400",
    "https://images.unsplash.com/photo-1522845015757-50bce044e5da?auto=format&fit=crop&q=80&w=400",
    "https://images.unsplash.com/photo-1474418397713-7eee21471180?auto=format&fit=crop&q=80&w=400",
    "https://images.unsplash.com/photo-1506126613408-eca07ce68773?auto=format&fit=crop&q=80&w=400",
    "https://images.unsplash.com/photo-1518241353330-0f7941c2d9b5?auto=format&fit=crop&q=80&w=400"
  ];

  useEffect(() => {
    if (currentTab === 'blog' && news.length === 0) {
      setLoadingNews(true);
      const rssUrl = encodeURIComponent("https://news.google.com/rss/search?q=kesehatan+mental&hl=id&gl=ID&ceid=ID:id");
      fetch(`https://api.rss2json.com/v1/api.json?rss_url=${rssUrl}`)
        .then(res => res.json())
        .then(data => {
          if(data.items) {
            setNews(data.items);
            setCurrentNewsPage(1);
          }
        })
        .finally(() => setLoadingNews(false));
    }
  }, [currentTab, news.length]);
  return (
    <div className="landing-screen">
      <nav className="landing-nav">
        <div className="nav-logo" onClick={() => setCurrentTab('home')} style={{cursor: 'pointer'}}>
          <img src={`${import.meta.env.BASE_URL}logo.png`} alt="PsycHelp Logo" />
          <span>PsycHelp</span>
        </div>
        <ul className="nav-links">
          <li><a href="#home" className={currentTab === 'home' ? 'active-nav' : ''} onClick={(e) => { e.preventDefault(); setCurrentTab('home'); }}>{t.nav.home}</a></li>
          <li><a href="#about" className={currentTab === 'about' ? 'active-nav' : ''} onClick={(e) => { e.preventDefault(); setCurrentTab('about'); }}>{t.nav.about}</a></li>
          <li><a href="#howItWorks" className={currentTab === 'howItWorks' ? 'active-nav' : ''} onClick={(e) => { e.preventDefault(); setCurrentTab('howItWorks'); }}>{t.nav.howItWorks}</a></li>
          <li><a href="#whyPsycHelp" className={currentTab === 'healthTips' ? 'active-nav' : ''} onClick={(e) => { e.preventDefault(); setCurrentTab('healthTips'); }}>{t.nav.whyPsycHelp}</a></li>
          <li><a href="#" onClick={(e) => { e.preventDefault(); onOpenGames(); }}>Relaksasi</a></li>
          <li><a href="#team" className={currentTab === 'team' ? 'active-nav' : ''} onClick={(e) => { e.preventDefault(); setCurrentTab('team'); }}>{t.nav.team}</a></li>
          <li><a href="#blog" className={currentTab === 'blog' ? 'active-nav' : ''} onClick={(e) => { e.preventDefault(); setCurrentTab('blog'); }}>{t.nav.blog}</a></li>
        </ul>
        <div className="nav-actions">
          <div className="lang-select" onClick={toggleLang} style={{cursor:"pointer"}}>{language} <svg width="10" height="6" viewBox="0 0 10 6" fill="none"><path d="M1 1L5 5L9 1" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round"/></svg></div>
          <button className="nav-login-btn" onClick={onLoginClick}>{t.nav.login}</button>
          <button className="nav-subscribe-btn" onClick={onStartChat}>{t.nav.chatYaya}</button>
        </div>
      </nav>

      {currentTab === 'home' && (
      <div className="landing-main">
        <div className="hero-content">
          <h1 className="hero-title">
            Your <span className="circled-text">Mental<svg className="circle-sketch" viewBox="0 0 150 50"><path d="M10,25 Q30,5 75,5 T140,25 Q120,45 75,45 T10,25 Z" fill="none" stroke="#a78bfa" strokeWidth="2.5"/></svg></span><br />
            Health Matter
          </h1>
          <p className="hero-subtitle">
            Here you can find resources, tips, and support to<br/>
            help you improve your mental health.
          </p>
          <div className="hero-cta">
            <button className="btn-text-icon" onClick={onStartQuiz}>
              {t.hero.btnQuiz} <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><circle cx="12" cy="12" r="10"/><path d="M12 16l4-4-4-4M8 12h8"/></svg>
            </button>
            <button className="btn-primary-pill" onClick={onStartChat}>{t.nav.chatYaya}</button>
          </div>


        </div>

        <div className="hero-visuals" style={{ position: 'relative', height: '100%', minHeight: '500px' }}>

        </div>

        <div className="floating-btn-container" style={{ position: 'absolute', bottom: '120px', left: '50%', transform: 'translateX(-50%)', zIndex: 10 }}>
          <button style={{ 
            padding: '16px 60px', 
            fontSize: '14px', 
            fontWeight: '600', 
            color: '#ffffff', 
            letterSpacing: '4px', 
            textTransform: 'uppercase', 
            borderRadius: '100px', 
            cursor: 'pointer', 
            background: 'rgba(255, 255, 255, 0.05)', 
            backdropFilter: 'blur(8px)',
            border: '1px solid rgba(255,255,255,0.8)', 
            transition: 'all 0.3s' 
          }} 
          onMouseEnter={(e) => { e.currentTarget.style.background = 'rgba(255, 255, 255, 0.15)'; e.currentTarget.style.boxShadow = '0 0 15px rgba(255,255,255,0.3)'; }} 
          onMouseLeave={(e) => { e.currentTarget.style.background = 'rgba(255, 255, 255, 0.05)'; e.currentTarget.style.boxShadow = 'none'; }} 
          onClick={onLoginClick}>
            GET STARTED
          </button>
        </div>
      </div>
      )}

      {/* Removed landing-cards per request */}

      {currentTab === 'healthTips' && (
      <div id="whyPsycHelp" className="health-tips-section">
        <h2 className="section-heading">{t.healthTips.heading}</h2>
        <PaginatedGrid 
          items={[
            { icon: '🧘‍♀️', title: t.healthTips.breathing, desc: t.healthTips.breathingDesc },
            { icon: '📵', title: t.healthTips.detox, desc: t.healthTips.detoxDesc },
            { icon: '🛡️', title: t.healthTips.boundaries, desc: t.healthTips.boundariesDesc }
          ]}
          itemsPerPage={2}
          gridStyle={{}}
          renderItem={(item, idx) => <ExpandableTipCard key={idx} item={item} />}
        />
      </div>
      )}

      {/* ── ABOUT SECTION ── */}
      {currentTab === 'about' && (
      <div id="about" className="health-tips-section">
        <h2 className="section-heading">{t.sections?.about.title || 'Tentang Kami'}</h2>
        <div className="tips-grid" style={{ maxWidth: '800px' }}>
          <div className="tip-card" style={{ padding: '40px' }}>
            <p style={{ fontSize: '18px', lineHeight: '1.6', color: 'var(--text-gray)' }}>
              {t.sections?.about.desc || 'Deskripsi Tentang Kami'}
            </p>
          </div>
        </div>
      </div>
      )}

      {/* ── HOW IT WORKS SECTION ── */}
      {currentTab === 'howItWorks' && (
      <div id="howItWorks" className="health-tips-section">
        <h2 className="section-heading">{t.sections?.howItWorks.title || 'Cara Kerja'}</h2>
        <PaginatedGrid 
          items={[
            { icon: '📝', title: t.sections?.howItWorks.step1 || 'Step 1', desc: t.sections?.howItWorks.step1Desc || 'Desc 1' },
            { icon: '💬', title: t.sections?.howItWorks.step2 || 'Step 2', desc: t.sections?.howItWorks.step2Desc || 'Desc 2' },
            { icon: '🌱', title: t.sections?.howItWorks.step3 || 'Step 3', desc: t.sections?.howItWorks.step3Desc || 'Desc 3' }
          ]}
          itemsPerPage={2}
          gridStyle={{}}
          renderItem={(item, idx) => <ExpandableTipCard key={idx} item={item} />}
        />
      </div>
      )}

      {/* ── TEAM SECTION ── */}
      {currentTab === 'team' && (
      <div id="team" className="health-tips-section">
        <h2 className="section-heading">{t.sections?.team.title || 'Tim Kami'}</h2>
        <PaginatedGrid 
          items={[
            { icon: 'Y', title: t.sections?.team.member1 || 'Member 1', desc: t.sections?.team.role1 || 'Role 1', color: 'var(--purple-main)' },
            { icon: 'A', title: t.sections?.team.member2 || 'Member 2', desc: t.sections?.team.role2 || 'Role 2', color: 'var(--purple-light)' }
          ]}
          itemsPerPage={1}
          gridStyle={{ maxWidth: '400px', margin: '0 auto' }}
          renderItem={(item, idx) => <ExpandableTipCard key={idx} item={item} isTeam={true} />}
        />
      </div>
      )}

      {/* ── BLOG SECTION ── */}
      {currentTab === 'blog' && (
      <div id="blog" className="health-tips-section">
        <h2 className="section-heading">{t.sections?.blog.title || 'Blog'}</h2>
        
        {loadingNews ? (
          <div style={{ textAlign: 'center', padding: '60px 20px', color: 'var(--text-gray)' }}>
            <div className="spinner"></div>
            <p>Memuat berita terbaru, harap tunggu...</p>
          </div>
        ) : (
          <>
            <div className="tips-grid" style={{ maxWidth: '1400px', display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '32px', margin: '0 auto' }}>
              {news.length === 0 && !loadingNews ? (
                 <p style={{ textAlign: 'center', gridColumn: '1 / -1', fontSize: '18px' }}>Tidak ada berita saat ini.</p>
              ) : (
                currentNews.map((item, idx) => {
                  const THUMBNAILS = [
                    "https://images.unsplash.com/photo-1493836512294-502baa1986e2?auto=format&fit=crop&q=80&w=400",
                    "https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?auto=format&fit=crop&q=80&w=400",
                    "https://images.unsplash.com/photo-1522845015757-50bce044e5da?auto=format&fit=crop&q=80&w=400",
                    "https://images.unsplash.com/photo-1474418397713-7eee21471180?auto=format&fit=crop&q=80&w=400",
                    "https://images.unsplash.com/photo-1506126613408-eca07ce68773?auto=format&fit=crop&q=80&w=400",
                    "https://images.unsplash.com/photo-1518241353330-0f7941c2d9b5?auto=format&fit=crop&q=80&w=400"
                  ];
                  const thumbIdx = ((currentNewsPage - 1) * newsPerPage + idx) % THUMBNAILS.length;
                  const thumb = item.thumbnail || THUMBNAILS[thumbIdx];
                  return (
                    <div key={idx} className="tip-card" style={{ textAlign: 'left', display: 'flex', gap: '24px', padding: '32px' }}>
                      <div style={{ width: '160px', height: '160px', background: 'var(--border-color)', borderRadius: '16px', overflow: 'hidden', flexShrink: 0 }}>
                        <img src={thumb} alt="thumbnail" style={{width:'100%', height:'100%', objectFit:'cover'}} />
                      </div>
                      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
                        <h3 style={{ fontSize: '20px', marginBottom: '12px', lineHeight: '1.4' }}>{item.title}</h3>
                        <a href={item.link} target="_blank" rel="noopener noreferrer" style={{ color: '#A78BFA', textDecoration: 'none', fontWeight: 'bold', fontSize: '15px' }}>Baca selengkapnya →</a>
                      </div>
                    </div>
                  );
                })
              )}
            </div>

            {totalNewsPages > 1 && (
              <div style={{ display: 'flex', justifyContent: 'center', gap: '12px', marginTop: '48px', paddingBottom: '40px' }}>
                {Array.from({ length: totalNewsPages }).map((_, i) => (
                  <button 
                    key={i} 
                    onClick={() => setCurrentNewsPage(i + 1)}
                    style={{
                      width: '44px', height: '44px', borderRadius: '50%',
                      border: '1px solid rgba(255,255,255,0.2)',
                      background: currentNewsPage === i + 1 ? 'var(--purple-main)' : 'rgba(255,255,255,0.05)',
                      color: 'white', fontWeight: 'bold', fontSize: '16px', cursor: 'pointer',
                      transition: 'all 0.2s ease',
                      boxShadow: currentNewsPage === i + 1 ? '0 4px 12px rgba(88, 112, 88, 0.4)' : 'none'
                    }}
                  >
                    {i + 1}
                  </button>
                ))}
              </div>
            )}
          </>
        )}
      </div>
      )}
    </div>
  );
}

// ── QUIZ SCREEN ──────────────────────────────────────────
function QuizScreen({ onComplete, onCancel }) {
  const { t } = useContext(LanguageContext);
  const [step, setStep] = useState('intro'); // 'intro' | number | 'result'
  const [currentQ, setCurrentQ] = useState(0);

  const [jarItems, setJarItems] = useState([]);
  const GRATITUDE_OPTIONS = ["Kesehatan", "Keluarga", "Diri Sendiri", "Hari yang cerah", "Makanan Enak", "Tempat Tinggal", "Teman Baik", "Pekerjaan", "Waktu Istirahat"];

  const [answers, setAnswers] = useState([]);
  const [selected, setSelected] = useState(null);
  const [animating, setAnimating] = useState(false);
  const [result, setResult] = useState(null);
  const [scorePercent, setScorePercent] = useState(0);
  const [animatedScore, setAnimatedScore] = useState(0);
  const [questions, setQuestions] = useState([]);

  const totalQ = questions.length || 10;
  const progress = Math.round(((currentQ) / totalQ) * 100);


  const handleOptionClick = (score) => {
    if (animating) return;
    setSelected(score);
    setTimeout(() => {
      setAnimating(true);
      setTimeout(() => {
        const newAnswers = [...answers, score];
        setAnswers(newAnswers);
        if (currentQ < totalQ - 1) {
          setCurrentQ(currentQ + 1);
          setSelected(null);
          setAnimating(false);
        } else {
          const total = newAnswers.reduce((a, b) => a + b, 0);
          const pct = Math.round(100 - (total / (totalQ * 3)) * 100);
          setScorePercent(pct);
          const res = QUIZ_RESULTS.find(r => pct >= r.min && pct <= r.max);
          setResult(res);
          setStep('game');
          setAnimating(false);
        }
      }, 300);
    }, 400); // pause to show selection
  };

  const goNext = () => {
    if (animating) return;
    setAnimating(true);
    setTimeout(() => {
      if (step === 'intro') {
        
        const shuffled = [...QUIZ_POOL].sort(() => 0.5 - Math.random());
        const shuffledWithOpts = shuffled.map(q => ({
          ...q,
          options: [...q.options].sort(() => 0.5 - Math.random())
        }));
        setQuestions(shuffledWithOpts.slice(0, 10));

        setStep('question');
        setCurrentQ(0);
        setSelected(null);
      }
      setAnimating(false);
    }, 250);
  };

  const q = questions[currentQ];

  return (
    <div className="quiz-fullscreen">
      {/* Background blobs */}
      <div className="qfs-blob qfs-blob-1" />
      <div className="qfs-blob qfs-blob-2" />

      <div className={`qfs-card ${animating ? 'fading' : ''}`}>
        <button className="qfs-close-btn" onClick={onCancel} title="Batal & Kembali">
           <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
        </button>

        {/* INTRO */}
        {step === 'intro' && (
          <div className="qfs-intro">
            <div className="qfs-logo">
              <img src="/logo.png" alt="PsycHelp Logo" className="app-logo-img" />
            </div>
            <span className="qfs-big-emoji">🧩</span>
            <h1>Cek Kondisi Mental Kamu</h1>
            <p>{t.quiz.desc}</p>
            <div className="qfs-meta">
              <span>📋 10 pertanyaan</span>
              <span>⏱ ~3 menit</span>
              <span>🔒 Privat</span>
            </div>
            <p className="qfs-note">Jawab sejujurnya ya — gak ada yang benar atau salah di sini 💜</p>
            <button className="qfs-primary-btn" onClick={goNext}>Mulai Sekarang →</button>
          </div>
        )}

        {/* QUESTION */}
        {step === 'question' && q && (
          <div className="qfs-question">
            <div className="qfs-logo">
              <img src="/logo.png" alt="PsycHelp Logo" className="app-logo-img" />
            </div>
            <div className="qfs-progress-wrap">
              <div className="qfs-progress-bar" style={{ width: `${progress}%` }} />
            </div>
            <span className="qfs-counter">{currentQ + 1} / {totalQ}</span>
            <span className="qfs-q-emoji">{q.emoji}</span>
            <h2 className="qfs-q-text">{q.question}</h2>
            <div className="qfs-options">
              {q.options.map((opt, i) => (
                <button
                  key={i}
                  className={`qfs-option ${selected === opt.score ? 'selected' : ''}`}
                  onClick={() => handleOptionClick(opt.score)}
                >
                  <span className="qfs-opt-letter">{String.fromCharCode(65 + i)}</span>
                  {opt.text}
                </button>
              ))}
            </div>
          </div>
        )}

        
        {/* GAME: GRATITUDE JAR */}
        {step === 'game' && (
          <div className="qfs-game">
            <h2 className="qfs-q-text" style={{marginBottom: '16px'}}>Toples Rasa Syukur</h2>
            <p className="qfs-result-desc" style={{marginBottom: '24px'}}>Sebelum melihat hasil, mari fokus pada hal positif. Pilih 3 hal yang paling kamu syukuri hari ini.</p>
            
            <div className="gratitude-jar-wrap">
               <div className="gratitude-jar">
                  <div className="jar-lid"></div>
                  <div className="jar-glass">
                     {jarItems.map((item, i) => (
                        <div key={i} className="jar-item-bubble">{item}</div>
                     ))}
                  </div>
               </div>
            </div>

            <div className="gratitude-options">
               {GRATITUDE_OPTIONS.map((opt, i) => {
                 const isSelected = jarItems.includes(opt);
                 return (
                   <button 
                     key={i} 
                     className={`gratitude-pill ${isSelected ? 'selected' : ''}`}
                     disabled={isSelected || jarItems.length >= 3}
                     onClick={() => setJarItems([...jarItems, opt])}
                   >
                     {opt}
                   </button>
                 );
               })}
            </div>

            {jarItems.length >= 3 && (
               <button className="qfs-primary-btn" style={{marginTop: '32px', animation: 'fadeUp 0.5s ease forwards'}} onClick={() => {
                 setAnimating(true);
                 setTimeout(() => {
                   setStep('result');
                   setAnimating(false);
                 }, 300);
               }}>
                 Lihat Hasil Aura Mental Saya ✨
               </button>
            )}
          </div>
        )}

        {/* RESULT */}
        {step === 'result' && result && (
          <div className="qfs-result">
            <div className="qfs-logo">
              <img src="/logo.png" alt="PsycHelp Logo" className="app-logo-img" />
            </div>
            <div className="qfs-aura-wrap" style={{ 
               width: '180px', height: '180px', 
               borderRadius: '50%', 
               background: `radial-gradient(circle, ${result.color} 0%, transparent 70%)`,
               margin: '0 auto 24px auto',
               display: 'flex', alignItems: 'center', justifyContent: 'center',
               boxShadow: `0 0 50px ${result.color}88`
            }}>
               <span style={{ fontSize: '72px' }}>{result.emoji}</span>
            </div>
            
            <h3 style={{ color: result.color, margin: 0, textTransform: 'uppercase', letterSpacing: '2px', fontSize: '14px', fontWeight: 'bold' }}>{result.persona}</h3>
            <h2 className="qfs-result-label" style={{ color: 'var(--text-dark)', marginTop: '8px' }}>{result.label}</h2>
            <p className="qfs-result-desc">{result.description}</p>

            <div className="qfs-tips">
              <span className="qfs-tips-title">💡 Langkah Selanjutnya</span>
              {result.tips.map((tip, i) => (
                <div key={i} className="qfs-tip-item">
                  <span className="qfs-tip-dot" style={{ background: result.color }} />
                  {tip}
                </div>
              ))}
            </div>

            <button className="qfs-primary-btn" onClick={() => onComplete(result, scorePercent)}>
              💬 Curhat sama Yaya tentang ini
            </button>
            <button className="qfs-secondary-btn" onClick={() => {
              setStep('intro'); setAnswers([]); setSelected(null); setCurrentQ(0); setAnimatedScore(0); setResult(null); setJarItems([]);
            }}>
              🔄 {t.quiz.retakeBtn}
            </button>
          </div>
        )}
      </div>
    </div>
  );
}


// ── GAMES SCREEN ─────────────────────────────────────────
function GamesScreen({ onBack, currentTab, setCurrentTab, onStartChat, onLoginClick }) {
  const { language, setLanguage, t } = useContext(LanguageContext);
  const toggleLang = () => setLanguage(language === 'ID' ? 'EN' : 'ID');
  const [activeGame, setActiveGame] = useState(null);
  const [breathPhase, setBreathPhase] = useState('in'); 
  const [tarotSelected, setTarotSelected] = useState(null);
  const [tarotFlipped, setTarotFlipped] = useState(false);

  const TAROT_CARDS = useMemo(() => {
    const cards = [
      { title: "The Star 🌟", desc: "Harapan dan Pemulihan. Hari ini adalah awal yang baik untuk memaafkan dirimu sendiri." },
      { title: "The Sun ☀️", desc: "Kehangatan dan Energi. Sesuatu yang baik akan terjadi jika kamu berfokus pada hal positif." },
      { title: "The Moon 🌙", desc: "Intuisi. Jangan abaikan perasaanmu hari ini. Dengarkan apa yang tubuhmu butuhkan." },
      { title: "The Fool 🃏", desc: "Awal yang baru. Jangan takut mengambil langkah pertama meskipun kamu belum tahu ke mana arahnya." },
      { title: "The Empress 🌺", desc: "Cinta dan Perawatan Diri. Luangkan waktu untuk memanjakan dirimu hari ini, kamu pantas mendapatkannya." },
      { title: "The Magician 🪄", desc: "Kekuatan Batin. Kamu memiliki semua yang kamu butuhkan untuk mengatasi tantangan hari ini." },
      { title: "The World 🌍", desc: "Pencapaian. Sadarilah seberapa jauh kamu telah melangkah. Rayakan setiap kemenangan kecilmu." }
    ];
    return cards.sort(() => 0.5 - Math.random());
  }, [activeGame]);


  useEffect(() => {
    if (activeGame === 'breath') {
      const interval = setInterval(() => {
        setBreathPhase(p => p === 'in' ? 'hold' : p === 'hold' ? 'out' : 'in');
      }, 4000);
      return () => clearInterval(interval);
    }
  }, [activeGame]);

  if (activeGame === 'breath') {
    return (
      <div className="quiz-fullscreen" style={{ flexDirection: 'column', background: '#0F172A', color: 'white' }}>
        <button className="qfs-close-btn" onClick={() => setActiveGame(null)} style={{ color: 'white', background: 'rgba(255,255,255,0.1)', borderColor: 'transparent', fontSize: '20px' }}>✕</button>
        <h2 style={{ marginBottom: '80px', fontFamily: "'Fraunces', serif" }}>Breathing Sync</h2>
        <div className={`breath-circle ${breathPhase}`}>
          {breathPhase === 'in' ? 'Tarik Napas...' : breathPhase === 'hold' ? 'Tahan...' : 'Hembuskan...'}
        </div>
      </div>
    );
  }

  if (activeGame === 'tarot') {
    return (
      <div className="quiz-fullscreen tarot-bg-dark" style={{ flexDirection: 'column', color: 'white', overflow: 'hidden' }}>
        <div className="lightning-flash"></div>
        <button className="qfs-close-btn" onClick={() => { setActiveGame(null); setTarotSelected(null); setTarotFlipped(false); }} style={{ color: 'white', background: 'rgba(255,255,255,0.1)', borderColor: 'transparent', fontSize: '20px', zIndex: 10 }}>✕</button>
        <h2 style={{ marginBottom: '16px', fontFamily: "'Fraunces', serif", fontSize: '32px', zIndex: 10, position: 'relative' }}>Pilih Kartumu Hari Ini</h2>
        <p style={{ marginBottom: '40px', color: 'rgba(255,255,255,0.7)', zIndex: 10, position: 'relative' }}>Satu pesan alam semesta khusus untuk kesehatan mentalmu hari ini.</p>
        
        <div style={{ display: 'flex', gap: '20px', justifyContent: 'center' }}>
          {[0, 1, 2].map((idx) => {
             const isThisSelected = tarotSelected === idx;
             const isOtherSelected = tarotSelected !== null && !isThisSelected;
             
             return (
               <div 
                 key={idx} 
                 className={`tarot-card ${isThisSelected ? 'selected' : ''} ${isOtherSelected ? 'hidden' : ''}`}
                 onClick={() => {
                   if (tarotSelected !== null) return;
                   setTarotSelected(idx);
                   setTimeout(() => setTarotFlipped(true), 600);
                 }}
               >
                 <div className={`tarot-inner ${isThisSelected && tarotFlipped ? 'flipped' : ''}`}>
                    <div className="tarot-front">
                    </div>
                    <div className="tarot-back">
                      <h3 style={{ margin: '0 0 16px 0', fontSize: '24px' }}>{TAROT_CARDS[idx].title}</h3>
                      <p style={{ fontSize: '14px', lineHeight: '1.6' }}>{TAROT_CARDS[idx].desc}</p>
                    </div>
                 </div>
               </div>
             )
          })}
        </div>
        
        {tarotFlipped && (
          <button className="btn-primary-pill" style={{ marginTop: '40px', animation: 'fadeUp 0.5s ease forwards' }} onClick={() => { setTarotSelected(null); setTarotFlipped(false); }}>
            Main Lagi
          </button>
        )}
      </div>
    );
  }

  return (
    <div className="landing-screen">
      <nav className="landing-nav">
        <div className="nav-logo" onClick={() => { setCurrentTab('home'); onBack(); }} style={{cursor: 'pointer'}}>
          <img src="/logo.png" alt="PsycHelp Logo" />
          <span>PsycHelp</span>
        </div>
        <ul className="nav-links">
          <li><a href="#home" onClick={(e) => { e.preventDefault(); setCurrentTab('home'); onBack(); }}>{t.nav.home}</a></li>
          <li><a href="#about" onClick={(e) => { e.preventDefault(); setCurrentTab('about'); onBack(); }}>{t.nav.about}</a></li>
          <li><a href="#howItWorks" onClick={(e) => { e.preventDefault(); setCurrentTab('howItWorks'); onBack(); }}>{t.nav.howItWorks}</a></li>
          <li><a href="#whyPsycHelp" onClick={(e) => { e.preventDefault(); setCurrentTab('healthTips'); onBack(); }}>{t.nav.whyPsycHelp}</a></li>
          <li><a href="#" className="active-nav" onClick={(e) => { e.preventDefault(); }}>Relaksasi</a></li>
          <li><a href="#team" onClick={(e) => { e.preventDefault(); setCurrentTab('team'); onBack(); }}>{t.nav.team}</a></li>
          <li><a href="#blog" onClick={(e) => { e.preventDefault(); setCurrentTab('blog'); onBack(); }}>{t.nav.blog}</a></li>
        </ul>
        <div className="nav-actions">
          <div className="lang-select" onClick={toggleLang} style={{cursor:"pointer"}}>{language} <svg width="10" height="6" viewBox="0 0 10 6" fill="none"><path d="M1 1L5 5L9 1" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round"/></svg></div>
          <button className="nav-login-btn" onClick={onLoginClick}>{t.nav.login}</button>
          <button className="nav-subscribe-btn" onClick={onStartChat}>{t.nav.chatYaya}</button>
        </div>
      </nav>
      <div className="landing-main" style={{ paddingTop: '100px', flexDirection: 'column' }}>
        <h1 className="hero-title" style={{ textAlign: 'center', color: 'white' }}>Pusat Relaksasi</h1>
        <p className="hero-subtitle" style={{ textAlign: 'center', marginBottom: '60px', color: 'rgba(255,255,255,0.8)' }}>Pilih mini-game untuk menenangkan pikiranmu sejenak.</p>
        
        <div className="tips-grid" style={{ maxWidth: '1000px', margin: '0 auto' }}>
          <div className="tip-card" onClick={() => setActiveGame('tarot')} style={{ cursor: 'pointer', textAlign: 'center', padding: '40px' }}>
            <span style={{ fontSize: '64px', display: 'block', marginBottom: '16px' }}>🎴</span>
            <h3>Kartu Tarot Afirmasi</h3>
            <p>Pilih satu kartu untuk menerima pesan alam semesta yang menenangkan pikiranmu hari ini.</p>
            <button className="btn-primary-pill" style={{ marginTop: '20px', background: '#9370DB' }}>Buka Kartu</button>
          </div>
          <div className="tip-card" onClick={() => setActiveGame('breath')} style={{ cursor: 'pointer', textAlign: 'center', padding: '40px' }}>
            <span style={{ fontSize: '64px', display: 'block', marginBottom: '16px' }}>🌬️</span>
            <h3>Breathing Sync</h3>
            <p>Latihan pernapasan 4-7-8 untuk menurunkan detak jantung secara instan.</p>
            <button className="btn-primary-pill" style={{ marginTop: '20px' }}>Mulai Napas</button>
          </div>
        </div>
      </div>
    </div>
  );
}

// ── MAIN APP ─────────────────────────────────────────────
export default function App() {
  const [language, setLanguage] = useState('ID');
  const t = locales[language];
  // 'landing' = landing screen, 'quiz' = quiz flow, 'chat' = chat screen
  const [appView, setAppView] = useState('landing');
  const [currentTab, setCurrentTab] = useState('home');
  const [pendingView, setPendingView] = useState(null);
  const [currentUser, setCurrentUser] = useState(null);
  const [isListening, setIsListening] = useState(false);
  const recognitionRef = useRef(null);
  const [quizResult, setQuizResult] = useState(null);

  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [chat, setChat] = useState(null);
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [affirmation] = useState(getRandomAffirmation());
  const [showQuickReplies, setShowQuickReplies] = useState(false);
  const [streamingText, setStreamingText] = useState('');
  const [chatHistory, setChatHistory] = useState([]);

  useEffect(() => {
    if ('SpeechRecognition' in window || 'webkitSpeechRecognition' in window) {
      const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
      recognitionRef.current = new SpeechRecognition();
      recognitionRef.current.continuous = false;
      recognitionRef.current.lang = 'id-ID';
      
      recognitionRef.current.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        setInput(prev => prev + ' ' + transcript);
      };
      
      recognitionRef.current.onend = () => {
        setIsListening(false);
      };
    }
  }, []);

  const toggleListening = () => {
    if (!recognitionRef.current) return alert('Browser kamu tidak mendukung fitur suara.');
    if (isListening) {
      recognitionRef.current.stop();
      setIsListening(false);
    } else {
      recognitionRef.current.start();
      setIsListening(true);
    }
  };
  const messagesEndRef = useRef(null);
  const textareaRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isLoading, streamingText]);

  const initChat = async () => {
    try {
      const genAI = new GoogleGenerativeAI(API_KEY);
      const model = genAI.getGenerativeModel({ model: 'gemini-2.5-flash', systemInstruction: SYSTEM_INSTRUCTION });
      return model.startChat({ history: [] });
    } catch (error) { console.error('Init error:', error); return null; }
  };

  // Called when quiz is completed
  const handleQuizComplete = async (result, score) => {
    setQuizResult({ result, score });
    setAppView('chat');
    const newChat = await initChat();
    setChat(newChat);
    // Auto-send starter message from quiz result
    if (newChat) {
      const starterText = result.chatStarter;
      setMessages([{ id: Date.now(), role: 'user', text: starterText, time: getTime() }]);
      setIsLoading(true);
      setStreamingText('');
      try {
        const res = await newChat.sendMessageStream(starterText);
        let fullText = '';
        setIsLoading(false);
        for await (const chunk of res.stream) { fullText += chunk.text(); setStreamingText(fullText); }
        setMessages(prev => [...prev, { id: Date.now() + 1, role: 'ai', text: fullText, time: getTime() }]);
        setStreamingText('');
        setShowQuickReplies(true);
      } catch (error) {
        setIsLoading(false);
        setStreamingText('');
        setMessages(prev => [...prev, { id: Date.now() + 1, role: 'ai', text: 'Hei! Makasih udah cerita. Gue di sini buat dengerin kamu 💜', time: getTime() }]);
      }
    }
  };

  const sendMessage = async (text) => {
    const userText = text || input.trim();
    if (!userText || isLoading || !chat) return;
    setInput('');
    setShowQuickReplies(false);
    if (textareaRef.current) textareaRef.current.style.height = 'auto';
    setMessages(prev => [...prev, { id: Date.now(), role: 'user', text: userText, time: getTime() }]);
    setIsLoading(true);
    setStreamingText('');
    try {
      const res = await chat.sendMessageStream(userText);
      let fullText = '';
      setIsLoading(false);
      for await (const chunk of res.stream) { fullText += chunk.text(); setStreamingText(fullText); }
      setMessages(prev => [...prev, { id: Date.now() + 1, role: 'ai', text: fullText, time: getTime() }]);
      setStreamingText('');
      setShowQuickReplies(true);
    } catch (error) {
      setIsLoading(false);
      setStreamingText('');
      setMessages(prev => [...prev, { id: Date.now() + 1, role: 'ai', text: 'Aduh, ada gangguan koneksi... Coba lagi ya? 🙏', time: getTime() }]);
    }
  };

  const handleNewSession = async () => {
    if (messages.length > 0) {
      const preview = messages.find(m => m.role === 'user')?.text?.substring(0, 28) + '...' || 'Sesi baru';
      setChatHistory(prev => [{ id: Date.now(), preview: `💬 ${preview}`, messages: [...messages] }, ...prev.slice(0, 4)]);
    }
    setMessages([]); setStreamingText(''); setShowQuickReplies(false);
    const newChat = await initChat();
    setChat(newChat);
  };

  const handleLoadHistory = async (session) => {
    // Save current session if it has messages
    if (messages.length > 0) {
      const preview = messages.find(m => m.role === 'user')?.text?.substring(0, 28) + '...' || 'Sesi baru';
      setChatHistory(prev => [{ id: Date.now(), preview: `💬 ${preview}`, messages: [...messages] }, ...prev.filter(h => h.id !== session.id).slice(0, 3)]);
    }
    setMessages(session.messages);
    setStreamingText(''); 
    setShowQuickReplies(true);
    const loadedChat = await initChat(session.messages);
    setChat(loadedChat);
  };

  const handleRetakeQuiz = () => {
    setAppView('quiz');
    setMessages([]);
    setStreamingText('');
    setShowQuickReplies(false);
    setChat(null);
  };



  const handleStartChat = () => {
    if (!currentUser) {
      setPendingView('chat');
      setAppView('login');
      return;
    }
    handleDirectChat();
  };

  const handleStartQuiz = () => {
    if (!currentUser) {
      setPendingView('quiz');
      setAppView('login');
      return;
    }
    setAppView('quiz');
  };

  const handleDirectChat = async () => {
    setAppView('chat');
    setQuizResult(null); 
    
    // Fetch History
    try {
      const res = await fetch(`http://localhost:3001/api/messages/${currentUser}`);
      const history = await res.json();
      if (history && history.length > 0) {
         setMessages(history);
         const loadedChat = await initChat(history);
         setChat(loadedChat);
         return; // history loaded
      }
    } catch(e) {}

    const newChat = await initChat();
    setChat(newChat);
    if (newChat) {
      const starterText = "Halo Yaya! Gue pengen ngobrol santai aja nih.";
      const starterMsg = { username: currentUser, role: 'user', text: starterText, time: getTime() };
      setMessages([{ id: Date.now(), ...starterMsg }]);
      
      // Save to DB
      fetch('http://localhost:3001/api/messages', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(starterMsg) });

      setIsLoading(true);
      setStreamingText('');
      try {
        const res = await newChat.sendMessageStream(starterText);
        let fullText = '';
        setIsLoading(false);
        for await (const chunk of res.stream) { fullText += chunk.text(); setStreamingText(fullText); }
        
        const aiMsg = { username: currentUser, role: 'ai', text: fullText, time: getTime() };
        setMessages(prev => [...prev, { id: Date.now() + 1, ...aiMsg }]);
        fetch('http://localhost:3001/api/messages', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(aiMsg) });
        
        setStreamingText('');
        setShowQuickReplies(true);
      } catch (error) {
        setIsLoading(false);
        setStreamingText('');
        const fallbackMsg = { username: currentUser, role: 'ai', text: 'Halo! Ada yang pengen diceritain? Gue dengerin.', time: getTime() };
        setMessages(prev => [...prev, { id: Date.now() + 1, ...fallbackMsg }]);
        fetch('http://localhost:3001/api/messages', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(fallbackMsg) });
      }
    }
  };


  // ── LANDING VIEW ────────────────────────────────────────
  const renderView = () => {

  
  if (appView === 'login') {
    return <LoginScreen 
             onLoginSuccess={(u) => { 
               setCurrentUser(u); 
               if (pendingView === 'quiz') {
                 setAppView('quiz');
               } else {
                 handleDirectChat(); 
               }
               setPendingView(null);
             }} 
             onBack={() => setAppView('landing')} 
           />;
  }

  if (appView === 'profile') {
    return <ProfileScreen currentUser={currentUser} onBack={() => setAppView('chat')} onLogout={() => { setCurrentUser(null); setAppView('landing'); }} />;
  }
  
  if (appView === 'mood') {
    return <MoodTrackerScreen currentUser={currentUser} onBack={() => setAppView('chat')} />;
  }

  if (appView === 'landing') {
    return <LandingScreen 
      onStartQuiz={handleStartQuiz} 
      onStartChat={handleStartChat} 
      onLoginClick={() => setAppView('login')} 
      onOpenGames={() => setAppView('games')} 
      currentTab={currentTab}
      setCurrentTab={setCurrentTab}
    />;
  }

  // ── QUIZ VIEW ─────────────────────────────────────────
  
  if (appView === 'games') {
    return <GamesScreen 
      onBack={() => setAppView('landing')} 
      currentTab={currentTab}
      setCurrentTab={setCurrentTab}
      onStartChat={handleStartChat}
      onLoginClick={() => setAppView('login')}
    />;
  }
  if (appView === 'quiz') {
    return <QuizScreen onComplete={handleQuizComplete} onCancel={() => setAppView('landing')} />;
  }

  // ── CHAT VIEW ─────────────────────────────────────────
  return (
    <div className={`app-container ${!sidebarOpen ? 'sidebar-collapsed' : ''}`}>

      {/* SIDEBAR */}
      <aside className={`sidebar ${!sidebarOpen ? 'hidden' : ''}`}>
        <div className="sidebar-logo">
          <img src="/logo.png" alt="PsycHelp Logo" className="app-logo-img" />
        </div>

        <button className="new-chat-btn" onClick={handleNewSession} id="new-chat-btn">
          <span className="plus-icon">+</span> Sesi Baru
        </button>

        {/* Quiz Result Badge */}
        {quizResult && (
          <div className="sidebar-quiz-result" style={{ borderColor: quizResult.result.color + '44' }}>
            <span className="sqr-emoji">{quizResult.result.emoji}</span>
            <div>
              <span className="sqr-score" style={{ color: quizResult.result.color }}>{quizResult.score}%</span>
              <span className="sqr-label">{quizResult.result.label}</span>
            </div>
            <button className="sqr-retake" onClick={handleRetakeQuiz} title="Ulangi kuis">🔄</button>
          </div>
        )}

        {/* Affirmation */}
        <div className="affirmation-card">
          <span className="affirmation-label">✨ Kata Hari Ini</span>
          <p className="affirmation-text">{affirmation}</p>
        </div>

        {/* History */}
        {chatHistory.length > 0 && (
          <div className="history-section">
            <span className="sidebar-section-title">Riwayat</span>
            <div className="sidebar-history">
              {chatHistory.map((item, idx) => (
                <div key={idx} className={`history-item ${idx === 0 ? 'active' : ''}`} style={{ cursor: 'pointer', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <div onClick={() => handleLoadHistory(item)} style={{ flex: 1, overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                    {item.preview || item}
                  </div>
                  <button 
                    onClick={(e) => { e.stopPropagation(); setChatHistory(prev => prev.filter(h => (h.id ? h.id !== item.id : h !== item))); }}
                    style={{ background: 'none', border: 'none', color: 'rgba(255,255,255,0.5)', cursor: 'pointer', padding: '0 4px', fontSize: '12px' }}
                    title="Hapus riwayat"
                  >
                    ✕
                  </button>
                </div>
              ))}
            </div>
          </div>
        )}
      </aside>

      {/* MAIN CHAT */}
      <main className="chat-main">
        <header className="chat-header">
        <div className="header-left">
          <button className="back-btn" onClick={() => setAppView('landing')}>
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none"><path d="M19 12H5M12 19l-7-7 7-7" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/></svg>
          </button>
          <div className="bot-info">
            <div className="bot-avatar">
              <img src="/yaya-avatar.png" alt="Yaya" onError={(e) => { e.target.style.display='none'; e.target.nextSibling.style.display='flex'; }} />
              <div style={{display:'none', width:'100%', height:'100%', alignItems:'center', justifyContent:'center', background:'var(--purple-main)', color:'white'}}>Y</div>
            </div>
            <div>
              <h2>Yaya</h2>
              <span className="status">AI Companion</span>
            </div>
          </div>
        </div>
        <div className="header-actions" style={{ display: 'flex', gap: '12px' }}>
          <button onClick={() => setAppView('mood')} className="btn-secondary-pill" style={{ padding: '8px 16px' }}>📊 Mood</button>
          <button onClick={() => setAppView('profile')} className="btn-primary-pill" style={{ padding: '8px 16px', background: 'var(--purple-dark)' }}>👤 Profil</button>
        </div>
      </header>

        <div className="messages-container" id="messages-container">
          {messages.map((msg) => (
            <div key={msg.id} className={`message-row ${msg.role === 'user' ? 'user-row' : 'ai-row'}`}>
              {msg.role === 'ai' && <div className="msg-avatar ai-av">🌸</div>}
              <div className="message-content-wrapper">
                <span className="msg-sender">{msg.role === 'ai' ? 'Yaya' : 'Kamu'}</span>
                <div className={`message-bubble ${msg.role === 'ai' ? 'ai-bubble' : 'user-bubble'}`}
                  dangerouslySetInnerHTML={{ __html: renderMarkdown(msg.text) }}
                />
                <span className="msg-time">{msg.time}</span>
              </div>
              {msg.role === 'user' && <div className="msg-avatar user-av">K</div>}
            </div>
          ))}

          {streamingText && (
            <div className="message-row ai-row">
              <div className="msg-avatar ai-av">🌸</div>
              <div className="message-content-wrapper">
                <span className="msg-sender">Yaya</span>
                <div className="message-bubble ai-bubble streaming"
                  dangerouslySetInnerHTML={{ __html: renderMarkdown(streamingText) }}
                />
              </div>
            </div>
          )}

          {isLoading && !streamingText && (
            <div className="typing-row">
              <div className="msg-avatar ai-av">🌸</div>
              <div className="typing-bubble">
                <div className="typing-dot" /><div className="typing-dot" /><div className="typing-dot" />
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {showQuickReplies && messages.length > 0 && (
          <div className="quick-replies">
            {QUICK_REPLIES.map((qr, i) => (
              <button key={i} className="quick-reply-btn" onClick={() => sendMessage(qr)}>{qr}</button>
            ))}
          </div>
        )}

        <div className="input-area">
          <div className="input-wrapper">
            <textarea
              ref={textareaRef}
              id="message-input"
              className="message-textarea"
              placeholder="Ceritain apa yang lagi ada di pikiran kamu..."
              value={input}
              onChange={(e) => {
                setInput(e.target.value);
                e.target.style.height = 'auto';
                e.target.style.height = Math.min(e.target.scrollHeight, 120) + 'px';
                setShowQuickReplies(false);
              }}
              onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); sendMessage(); } }}
              rows={1}
              disabled={isLoading}
            />
            <button onClick={toggleListening} style={{ background: 'none', border: 'none', fontSize: '20px', cursor: 'pointer', color: isListening ? 'red' : 'var(--text-gray)', marginRight: '8px' }}>
              🎙️
            </button>
            <button className="send-btn" onClick={() => sendMessage()}
              disabled={!input.trim() || isLoading} id="send-btn">
              <svg viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z" /></svg>
            </button>
          </div>
          <p className="input-hint">Tekan <strong>Enter</strong> untuk kirim · <strong>Shift+Enter</strong> baris baru</p>
        </div>
      </main>
    </div>
  );
  };

  return (
    <LanguageContext.Provider value={{ language, setLanguage, t }}>
      {renderView()}
    </LanguageContext.Provider>
  );
}
