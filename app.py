from flask import Flask, render_template_string, abort

app = Flask(__name__)

# ============================================================
#  ДАННЫЕ СЕМЬИ
# ============================================================
FAMILY = {
    "photo": "https://i.postimg.cc/52530C54/a2004d30-bb60-47d4-9aed-96a655e99ee9.jpg",  # Общее семейное фото
    "title": "Семья Билола 💖",
    "words": [
        "Дорогие мои, спасибо, что вы есть. Вы — моя вселенная, моя поддержка и мой самый надежный тыл.",
        "Альфина, Абдурашид, Мехрибон, Сапурахон, Гафурчик, Бабушка — каждый из вас делает нашу жизнь ярче и теплее.",
        "Пусть впереди будет ещё много счастливых моментов, звонкого смеха и уютных вечеров вместе!",
        "Я вас бесконечно люблю ❤️"
    ],
}

MEMBERS = [
    {
        "slug": "mom", "name": "Альфина",
        "photo": "https://i.postimg.cc/WpJ0zZTJ/4a3ea694-db4c-4323-b5cd-175dc6abf950.jpg",
        "subtitle": "Мамочка • Хранительница тепла", "emoji": "👩‍🦰",
        "message": [
            "Мама, ты — сердце нашего дома.",
            "Твоя забота согревает даже в самый холодный день.",
            "Спасибо за терпение, мудрость и бесконечную любовь, которую ты даришь нам каждый день.",
        ],
    },
    {
        "slug": "dad", "name": "Абдурашид",
        "photo": "https://i.postimg.cc/bvssMXvz/f6bda65b-964f-431e-bddc-ab43bfa826c8.jpg",
        "subtitle": "Папа • Наша опора", "emoji": "👨‍🦱",
        "message": [
            "Папа, с тобой ничего не страшно.",
            "Ты научил нас быть сильными, честными и никогда не сдаваться.",
            "Спасибо за пример настоящего мужчины и за твою поддержку во всём.",
        ],
    },
    {
        "slug": "sister1", "name": "Мехрибон",
        "photo": "https://i.postimg.cc/QCqP1y1K/5246773315299387259.jpg",
        "subtitle": "Старшая сестра • Лучший друг", "emoji": "👧",
        "message": [
            "Мехрибон, с тобой каждый день — приключение.",
            "Спасибо за твои советы, смех и поддержку в любых ситуациях.",
            "Ты моя самая близкая душа и верный друг.",
        ],
    },
    {
        "slug": "sister2", "name": "Сапурахон",
        "photo": "https://i.postimg.cc/vBTDpJHB/ffef56ce-924a-472d-b92a-83688a221c49.jpg",
        "subtitle": "Младшая сестрёнка • Звёздочка", "emoji": "👧✨",
        "message": [
            "Сапурахон, ты — наше маленькое солнышко! ☀️",
            "Ты уже совсем большая (целых 7 лет!), умница и красавица.",
            "Пусть каждый твой день будет похож на сказку, а все желания обязательно сбудутся!",
        ],
    },
    {
        "slug": "bilol", "name": "Билол",
        "photo": "https://i.postimg.cc/C1rn5F68/89c3ee2b-39ea-4885-971f-525ba770efe8.jpg",
        "subtitle": "Это я • Создатель открытки", "emoji": "🧑‍💻",
        "message": [
            "Привет, это я! Тот самый, кто собрал эту открытку.",
            "Спасибо вам за то, что вы моя семья. Вы делаете меня счастливым.",
            "Я люблю вас больше всего на свете!",
        ],
    },
    {
        "slug": "brother", "name": "Гафурчик",
        "photo": "https://i.postimg.cc/pdXDL1Lb/5c98e1d7-10b8-461c-a291-c9bd2cbaea09.jpg",
        "subtitle": "Младший братик • Наш медвежонок", "emoji": "🧸",
        "message": [
            "Гафурчик, ты наш самый любимый и маленький богатырь! (4 годика!) 🧸",
            "Расти большим, сильным и здоровым, но никогда не переставай быть таким милым!",
            "Пусть у тебя будет миллион игрушек и самых весёлых игр со мной!",
        ],
    },
    {
        "slug": "grandma", "name": "Бабушка",
        "photo": "https://i.postimg.cc/pr70fMyL/1e03469c-e57c-43cb-b475-57041100ec88.jpg",
        "subtitle": "Хранительница семейных традиций", "emoji": "👵",
        "message": [
            "Дорогая бабушка! Спасибо за то, что делаешь для нашей семьи. Мы тебя очень сильно любим!",
            "Твоя забота, мудрость и тепло согревают нас каждый день. Спасибо за твои золотые руки и доброе сердце.",
            "Пожалуйста, береги себя. Ты — наше бесценное сокровище, и мы хотим, чтобы ты всегда была счастлива и здорова! ❤️"
        ],
    },
]

# ============================================================
#  СЧАСТЛИВЫЕ МОМЕНТЫ
# ============================================================
MOMENTS = [
    {"photo": "https://i.postimg.cc/13ztnxwB/43990a6f-be30-4902-9b5b-f5c9487ff4fc.jpg",
     "caption": "Наш счастливый момент ✨"},
    {"photo": "https://i.postimg.cc/zBTXZqZP/b550d388-ea63-490c-9358-9e48efa32570.jpg", "caption": "Время вместе 💖"},
    {"photo": "https://i.postimg.cc/NjLsG6vV/ab871959-88de-42ad-985e-680edfcdb170.jpg",
     "caption": "Теплые воспоминания 📸"},
    {"photo": "https://i.postimg.cc/V6Z4wPqn/36996bb4-9fdc-42bb-83af-85cf724dae6b.jpg",
     "caption": "Улыбки и радость 😊"},
]

# ============================================================
#  ШАБЛОНЫ
# ============================================================

BASE_STYLE = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&family=Marck+Script&display=swap');
  * { margin:0; padding:0; box-sizing:border-box; }
  body { font-family:'Montserrat', sans-serif; overflow-x:hidden; }
  .handwriting { font-family: 'Marck Script', cursive; }
  .nav a {
    padding:12px 26px; border-radius:50px; text-decoration:none;
    font-size:1em; font-weight:600; transition:all .3s; display:inline-block;
    cursor:pointer; border:none;
  }
  .nav a:hover { transform:scale(1.05) translateY(-3px); box-shadow: 0 10px 20px rgba(0,0,0,0.2); }
  .btn-grad {
    display:inline-block; padding:16px 45px; border-radius:50px;
    background:linear-gradient(45deg,#ff6b6b,#feca57); color:white;
    text-decoration:none; font-size:1.2em; font-weight:bold;
    box-shadow:0 10px 30px rgba(255,107,107,0.4);
    transition:all .3s; border: none; cursor: pointer;
  }
  .btn-grad:hover { transform:scale(1.05) translateY(-5px); box-shadow:0 15px 40px rgba(255,107,107,0.6); }
  .btn-blue { background:linear-gradient(45deg,#48dbfb,#1dd1a1); box-shadow:0 10px 30px rgba(72,219,251,0.4); color: white; text-decoration:none; display:inline-block; padding:12px 26px; border-radius:50px; font-weight:bold; font-size: 1em; border: none; cursor: pointer; transition:all .3s;}
  .btn-blue:hover { transform:scale(1.05) translateY(-3px); }
  .btn-purple { background:linear-gradient(45deg,#a29bfe,#6c5ce7); box-shadow:0 10px 30px rgba(108,92,231,0.4); color: white; text-decoration:none; display:inline-block; padding:16px 45px; border-radius:50px; font-weight:bold; font-size: 1.1em; border: none; cursor: pointer; transition:all .3s;}
  .btn-purple:hover { transform:scale(1.05) translateY(-5px); box-shadow:0 15px 40px rgba(108,92,231,0.6); }
  .btn-grey { background:#e0e0e0; color:#444; text-decoration:none; display:inline-block; padding:12px 26px; border-radius:50px; font-weight:bold; font-size: 1em; transition:all .3s; border:none; cursor:pointer;}
  .btn-grey:hover { background:#d0d0d0; transform:scale(1.05) translateY(-3px); }
</style>
"""

# ---------- ГЛАВНАЯ ----------
INDEX_HTML = """
<!DOCTYPE html>
<html lang="ru"><head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>💌 Наша семья</title>
""" + BASE_STYLE + """
<style>
  body {
    min-height:100vh; padding:50px 20px;
    background:linear-gradient(135deg,#667eea,#764ba2,#f093fb,#667eea);
    background-size:400% 400%; animation:bg 20s ease infinite;
    position: relative;
  }
  @keyframes bg { 0%,100%{background-position:0% 50%} 50%{background-position:100% 50%} }

  .heart-bg {
    position: fixed; top: -50px; font-size: 20px; opacity: 0.4;
    animation: fall-bg linear infinite; pointer-events: none; z-index: 0;
  }
  @keyframes fall-bg {
    0% { transform: translateY(0) rotate(0deg); opacity: 0.6; }
    100% { transform: translateY(110vh) rotate(360deg); opacity: 0; }
  }

  .container { max-width:1200px; margin:0 auto; text-align:center; position: relative; z-index: 1; }
  h1 {
    font-size:clamp(2.5em,6vw,4em);
    background:linear-gradient(45deg,#fff,#feca57,#fff,#48dbfb,#fff);
    background-size: 300% 300%;
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
    background-clip:text; margin-bottom:15px; animation: text-shine 5s linear infinite;
    font-family: 'Marck Script', cursive;
  }
  @keyframes text-shine { 0%{background-position:0% 50%} 100%{background-position:100% 50%} }
  .subtitle { color:white; font-size:1.3em; margin-bottom:40px; opacity:.9; text-shadow: 0 2px 10px rgba(0,0,0,0.3); font-weight:600;}

  .grid {
    display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr));
    gap:30px; margin-bottom:50px;
  }
  .person-card {
    background:rgba(255,255,255,0.95); border-radius:25px; overflow:hidden;
    text-decoration:none; color:#333;
    box-shadow:0 15px 40px rgba(0,0,0,0.25);
    transition:all .4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    display:flex; flex-direction:column; position: relative;
    opacity: 0; transform: translateY(30px);
    animation: card-in 0.8s ease forwards;
  }
  @keyframes card-in { to { opacity: 1; transform: translateY(0); } }

  .person-card:hover {
    transform:translateY(-15px) scale(1.05) rotate(1deg);
    box-shadow:0 30px 70px rgba(0,0,0,0.4);
    z-index: 2;
  }
  .person-card img {
    width:100%; aspect-ratio:1/1; object-fit:cover; display:block;
    transition: transform 0.5s ease;
  }
  .person-card:hover img { transform: scale(1.1); }
  .person-card .info { padding:25px; background: white; position: relative; z-index: 1;}
  .person-card h2 { font-size:1.6em; margin-bottom:5px; font-family: 'Marck Script', cursive; color: #333; }
  .person-card .sub { color:#888; font-size:.95em; font-weight: 600; }
  .emoji-badge {
    position: absolute; top: 15px; right: 15px; background: rgba(255,255,255,0.8);
    border-radius: 50%; width: 50px; height: 50px; display: flex; align-items: center; justify-content: center;
    font-size: 1.5em; box-shadow: 0 4px 10px rgba(0,0,0,0.1); backdrop-filter: blur(5px);
    transition: transform 0.3s;
  }
  .person-card:hover .emoji-badge { transform: scale(1.2) rotate(15deg); }

  .actions { display: flex; gap: 20px; justify-content: center; flex-wrap: wrap; margin-top: 20px; }
</style>
</head><body>

<div class="container">
  <h1>💌 Наша дружная семья</h1>
  <p class="subtitle">Нажми на любого, чтобы открыть его страничку 💖</p>
  <div class="grid">
    {% for m in members %}
    <a class="person-card" href="/member/{{ m.slug }}" style="animation-delay: {{ loop.index0 * 0.1 }}s;">
      <img src="{{ m.photo }}" alt="{{ m.name }}"
           onerror="this.src='https://placehold.co/400x400/eee/999?text={{ m.name }}'">
      <div class="emoji-badge">{{ m.emoji }}</div>
      <div class="info">
        <h2>{{ m.name }}</h2>
        <div class="sub">{{ m.subtitle }}</div>
      </div>
    </a>
    {% endfor %}
  </div>

  <div class="actions">
    <a class="btn-pink" href="/parents" style="background:linear-gradient(45deg,#fd79a8,#e84393); color:white; padding:16px 45px; border-radius:50px; text-decoration:none; font-weight:bold; font-size:1.1em; box-shadow:0 10px 30px rgba(232,67,147,0.4); transition:all .3s;">❤️ Наши любимые родители</a>
    <a class="btn-purple" href="/moments">📸 Наши моменты</a>
    <a class="btn-grad" href="/finale">🎁 И самое главное…</a>
  </div>
</div>

<script>
  const hearts = ['❤️','💖','💛','💜','💚'];
  for(let i=0; i<20; i++) {
    let h = document.createElement('div');
    h.className = 'heart-bg';
    h.innerText = hearts[Math.floor(Math.random()*hearts.length)];
    h.style.left = Math.random() * 100 + 'vw';
    h.style.animationDuration = (5 + Math.random() * 10) + 's';
    h.style.animationDelay = Math.random() * 5 + 's';
    document.body.appendChild(h);
  }
</script>
</body></html>
"""

# ---------- ЛИЧНАЯ СТРАНИЦА ----------
MEMBER_HTML = """
<!DOCTYPE html>
<html lang="ru"><head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>💌 {{ person.name }}</title>
""" + BASE_STYLE + """
<style>
  body {
    min-height:100vh; display:flex; align-items:center; justify-content:center;
    background:linear-gradient(135deg,#a1c4fd,#c2e9fb,#fbc2eb); background-size: 200% 200%;
    animation: bg-move 10s ease infinite;
    padding:40px 20px;
  }
  @keyframes bg-move { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }
  .card {
    background:rgba(255,255,255,0.95); border-radius:35px; padding:50px 40px;
    max-width:700px; width:100%; box-shadow:0 30px 80px rgba(0,0,0,.3);
    text-align:center; animation:rise .8s cubic-bezier(0.175, 0.885, 0.32, 1.275); position: relative;
    border: 2px solid rgba(255,255,255,0.5); backdrop-filter: blur(10px);
  }
  @keyframes rise { from{opacity:0;transform:translateY(50px) scale(0.9)} to{opacity:1;transform:translateY(0) scale(1)} }

  .photo-wrap { position: relative; display: inline-block; margin-bottom:25px; }
  .photo {
    width:240px; height:240px; object-fit:cover; border-radius:50%;
    border:8px solid #fff; box-shadow:0 15px 40px rgba(0,0,0,.2);
    transition: transform 0.4s;
  }
  .photo:hover { transform: scale(1.05) rotate(3deg); }
  .photo-glow {
    position: absolute; top:-10px; left:-10px; right:-10px; bottom:-10px;
    border-radius: 50%; background: linear-gradient(45deg, #ff6b6b, #feca57, #48dbfb, #ff9ff3);
    z-index: -1; filter: blur(15px); opacity: 0.6; animation: pulse 3s infinite alternate;
  }
  @keyframes pulse { from{transform:scale(1); opacity:0.4} to{transform:scale(1.1); opacity:0.7} }

  h1 {
    font-size:3.5em; font-family: 'Marck Script', cursive;
    background:linear-gradient(45deg,#ff6b6b,#feca57,#48dbfb);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
    background-clip:text; margin-bottom:5px;
  }
  .subtitle { color:#777; font-style:italic; font-size: 1.1em; margin-bottom:35px; font-weight: 600; }

  .message {
    background: rgba(255,255,255,0.6); padding: 25px; border-radius: 20px;
    border-left: 5px solid #feca57; margin-bottom: 20px;
  }
  .message p { font-size:1.2em; color:#444; line-height:1.8; margin-bottom:15px; }
  .message p:last-child { margin-bottom: 0; }

  .nav { margin-top:40px; display:flex; gap:15px; justify-content:center; flex-wrap:wrap; }
</style>
</head><body>
<div class="card">
  <div class="photo-wrap">
    <div class="photo-glow"></div>
    <img class="photo" src="{{ person.photo }}" alt="{{ person.name }}"
         onerror="this.src='https://placehold.co/400x400/eee/999?text={{ person.name }}'">
  </div>
  <h1>{{ person.name }}</h1>
  <div class="subtitle">{{ person.subtitle }}</div>
  <div class="message">
    {% for line in person.message %}<p>{{ line }}</p>{% endfor %}
  </div>
  <div class="nav">
    <a class="nav btn-grey" href="/">← Все</a>
    {% if next_person %}
      <a class="nav btn-blue" href="/member/{{ next_person.slug }}">Дальше: {{ next_person.name }} →</a>
    {% else %}
      <a class="nav btn-grad" href="/finale">🎁 В финал</a>
    {% endif %}
  </div>
</div>
</body></html>
"""

# ---------- СТРАНИЦА: РОДИТЕЛИ ----------
PARENTS_HTML = """
<!DOCTYPE html>
<html lang="ru"><head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>❤️ Наши любимые родители</title>
""" + BASE_STYLE + """
<style>
  body {
    min-height:100vh; padding:50px 20px;
    background:linear-gradient(135deg,#fdfbfb,#ebedee);
    display: flex; align-items: center; justify-content: center;
  }
  .wrap {
    max-width: 1000px; margin: 0 auto; text-align: center; background: white;
    padding: 60px 40px; border-radius: 40px; box-shadow: 0 30px 80px rgba(0,0,0,0.1);
  }
  h1 {
    font-size: clamp(2.5em, 5vw, 4em); font-family: 'Marck Script', cursive;
    background: linear-gradient(45deg, #fd79a8, #e84393);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; margin-bottom: 10px;
  }
  .subtitle { color: #888; font-size: 1.2em; margin-bottom: 50px; font-weight: bold; }

  .parents-photo {
    width: 100%; max-width: 600px; border-radius: 25px;
    box-shadow: 0 20px 50px rgba(253,121,168,0.2);
    border: 8px solid white; margin-bottom: 40px;
    transition: transform 0.4s;
  }
  .parents-photo:hover { transform: scale(1.02); }

  .love-text {
    background: linear-gradient(135deg, #fff5f8, #ffeef4);
    padding: 40px; border-radius: 25px; position: relative;
    border: 2px dashed #fd79a8;
  }
  .love-text p { font-size: 1.3em; color: #555; line-height: 1.8; margin-bottom: 15px; font-weight: 500; }
  .love-text p:last-child { margin-bottom: 0; font-weight: bold; font-family: 'Marck Script', cursive; font-size: 1.8em; color: #e84393; }

  .back-btn { display: inline-block; margin-top: 40px; }
</style>
</head><body>
<div class="wrap">
  <h1>❤️ Наши любимые родители</h1>
  <p class="subtitle">Люди, которые подарили нам весь этот мир</p>

  <!-- Фото мамы и папы -->
  <img class="parents-photo" src="https://i.postimg.cc/HLB901hn/8f12cebb-92e0-48b5-8a2b-e8eb8353ee5b.jpg" alt="Родители" onerror="this.src='https://placehold.co/600x400/eee/999?text=Родители'">

  <div class="love-text">
    <p>Дорогие мама и папа! Спасибо вам за жизнь, за вашу безграничную любовь и поддержку.</p>
    <p>Вы всегда рядом, в любую минуту готовы помочь, выслушать и дать мудрый совет. Вы научили нас ценить семью, быть честными и никогда не сдаваться.</p>
    <p>Мы очень вами гордимся и бесконечно благодарны за всё, что вы для нас делаете. Вы — наш главный пример в жизни!</p>
    <p>Мы вас очень сильно любим! ❤️</p>
  </div>

  <a class="btn-grey back-btn" href="/">← На главную</a>
</div>
</body></html>
"""

# ---------- ГАЛЕРЕЯ МОМЕНТОВ ----------
MOMENTS_HTML = """
<!DOCTYPE html>
<html lang="ru"><head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>📸 Счастливые моменты</title>
""" + BASE_STYLE + """
<style>
  body {
    min-height:100vh; padding:50px 20px;
    background:linear-gradient(135deg,#fbc2eb,#a6c1ee);
    background-size:200% 200%; animation:bg-move 15s ease infinite;
  }
  @keyframes bg-move { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }

  .container { max-width:1200px; margin:0 auto; text-align:center; }
  h1 {
    font-size:clamp(2.5em,6vw,3.5em); color: white; font-family: 'Marck Script', cursive;
    text-shadow: 0 4px 15px rgba(0,0,0,0.15); margin-bottom: 10px;
  }
  .subtitle { color:rgba(255,255,255,0.9); font-size:1.2em; margin-bottom:40px; font-weight: bold; }

  .masonry {
    column-count: 3;
    column-gap: 20px;
    margin-bottom: 40px;
  }
  @media (max-width: 900px) { .masonry { column-count: 2; } }
  @media (max-width: 600px) { .masonry { column-count: 1; } }

  .moment-card {
    break-inside: avoid;
    margin-bottom: 20px;
    border-radius: 20px;
    overflow: hidden;
    position: relative;
    cursor: pointer;
    box-shadow: 0 10px 30px rgba(0,0,0,0.15);
    transition: transform 0.3s, box-shadow 0.3s;
    background: #fff;
    opacity: 0; transform: translateY(30px);
    animation: card-in 0.8s ease forwards;
  }
  @keyframes card-in { to { opacity: 1; transform: translateY(0); } }

  .moment-card:hover {
    transform: translateY(-5px) scale(1.02);
    box-shadow: 0 20px 50px rgba(0,0,0,0.25);
  }

  .moment-card img {
    width: 100%; display: block;
    transition: transform 0.5s;
  }
  .moment-card:hover img { transform: scale(1.05); }

  .caption-overlay {
    position: absolute; bottom: 0; left: 0; right: 0;
    background: linear-gradient(transparent, rgba(0,0,0,0.8));
    color: white; padding: 40px 20px 20px;
    font-size: 1.1em; font-weight: bold; text-align: left;
    opacity: 0; transition: opacity 0.3s;
  }
  .moment-card:hover .caption-overlay { opacity: 1; }

  .lightbox {
    display: none; position: fixed; top: 0; left: 0; width: 100vw; height: 100vh;
    background: rgba(0,0,0,0.9); z-index: 1000; align-items: center; justify-content: center;
    flex-direction: column; padding: 20px;
  }
  .lightbox.active { display: flex; animation: fadeIn 0.3s; }
  @keyframes fadeIn { from{opacity:0} to{opacity:1} }
  .lightbox img {
    max-width: 90%; max-height: 80vh; border-radius: 15px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.5); border: 4px solid white;
    animation: zoomIn 0.4s;
  }
  @keyframes zoomIn { from{transform:scale(0.8); opacity:0} to{transform:scale(1); opacity:1} }
  .lightbox-caption { color: white; font-size: 1.5em; margin-top: 20px; font-family: 'Marck Script', cursive; }
  .lightbox-close {
    position: absolute; top: 20px; right: 30px; color: white; font-size: 3em;
    cursor: pointer; line-height: 1; transition: transform 0.2s;
  }
  .lightbox-close:hover { transform: scale(1.2) rotate(90deg); }

  .back-btn { margin-top: 30px; }
</style>
</head><body>
<div class="container">
  <h1>📸 Наши счастливые моменты</h1>
  <p class="subtitle">Столько тепла в каждом кадре...</p>

  <div class="masonry">
    {% for m in moments %}
    <div class="moment-card" style="animation-delay: {{ loop.index0 * 0.1 }}s;" onclick="openLightbox('{{ m.photo }}', '{{ m.caption }}')">
      <img src="{{ m.photo }}" alt="{{ m.caption }}"
           onerror="this.src='https://placehold.co/600x400/eee/999?text=Фото'">
      <div class="caption-overlay">{{ m.caption }}</div>
    </div>
    {% endfor %}
  </div>

  <a class="btn-grey back-btn" href="/">← На главную</a>
</div>

<div class="lightbox" id="lightbox" onclick="closeLightbox(event)">
  <span class="lightbox-close" onclick="closeLightbox(event, true)">&times;</span>
  <img id="lightbox-img" src="" alt="">
  <div class="lightbox-caption" id="lightbox-caption"></div>
</div>

<script>
  function openLightbox(src, caption) {
    document.getElementById('lightbox-img').src = src;
    document.getElementById('lightbox-caption').innerText = caption;
    document.getElementById('lightbox').classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox(e, force = false) {
    if (force || e.target.id === 'lightbox') {
      document.getElementById('lightbox').classList.remove('active');
      document.body.style.overflow = 'auto';
    }
  }

  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') closeLightbox(e, true);
  });
</script>
</body></html>
"""

# ---------- ФИНАЛ ----------
FINALE_HTML = """
<!DOCTYPE html>
<html lang="ru"><head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>💖 Наша семья вместе</title>
""" + BASE_STYLE + """
<style>
  body {
    min-height:100vh; padding:50px 20px;
    background:linear-gradient(135deg,#ff9a9e,#fad0c4,#ffd1ff);
    background-size:400% 400%; animation:bg 12s ease infinite;
    display: flex; align-items: center; justify-content: center;
  }
  @keyframes bg { 0%,100%{background-position:0% 50%} 50%{background-position:100% 50%} }
  .wrap { max-width:900px; margin:0 auto; text-align:center; background: rgba(255,255,255,0.85); backdrop-filter: blur(15px); padding: 50px 40px; border-radius: 40px; box-shadow: 0 30px 80px rgba(0,0,0,0.2); border: 1px solid rgba(255,255,255,0.5); }
  h1 {
    font-size:clamp(2.5em,5vw,4em); color:#333; font-family: 'Marck Script', cursive;
    margin-bottom:30px; text-shadow: 0 2px 10px rgba(255,255,255,0.8);
  }
  .family-photo {
    width:100%; max-width:750px; border-radius:25px;
    box-shadow:0 25px 60px rgba(0,0,0,.25);
    border:8px solid white; margin-bottom:40px;
    animation:rise .9s ease; transition: transform 0.4s;
  }
  .family-photo:hover { transform: scale(1.02); }
  @keyframes rise { from{opacity:0;transform:translateY(30px)} to{opacity:1;transform:none} }

  .words { margin-bottom:40px; }
  .words p { font-size:1.3em; color:#444; line-height:1.9; margin-bottom:18px; font-weight: 500; }
  .words p:first-child { font-size: 1.5em; font-weight: bold; color: #d63031; }

  .hearts { font-size:3em; margin:30px 0; }
  .hearts span { display:inline-block; animation:beat 1.2s infinite; }
  .hearts span:nth-child(2){animation-delay:.2s}
  .hearts span:nth-child(3){animation-delay:.4s}
  .hearts span:nth-child(4){animation-delay:.6s}
  .hearts span:nth-child(5){animation-delay:.8s}
  @keyframes beat { 0%,100%{transform:scale(1)} 50%{transform:scale(1.3)} }

  .secret-box {
    margin-top: 40px; padding: 30px; border-radius: 20px;
    background: linear-gradient(45deg, #fdcb6e, #e17055);
    color: white; font-size: 1.3em; font-weight: bold;
    display: none; animation: rise 0.5s ease;
    box-shadow: 0 15px 40px rgba(225, 112, 85, 0.4);
  }
</style>
</head><body>
<div class="wrap">
  <h1>💖 {{ family.title }}</h1>
  <img class="family-photo" src="{{ family.photo }}" alt="Семья"
       onerror="this.src='https://placehold.co/800x450/eee/999?text=Family'">

  <div class="words">
    {% for w in family.words %}<p>{{ w }}</p>{% endfor %}
  </div>

  <div class="hearts"><span>❤️</span><span>💛</span><span>💜</span><span>💚</span><span>🧡</span></div>

  <div class="actions" style="display: flex; gap: 20px; justify-content: center; flex-wrap: wrap;">
      <button class="btn-grad" onclick="showSecret()">🎁 Нажми на сюрприз!</button>
      <a class="btn-purple" href="/moments">📸 Моменты</a>
      <a class="btn-grey" href="/" style="padding: 16px 35px; border-radius: 50px; text-decoration: none; font-weight: bold; font-size: 1.1em;">← На главную</a>
  </div>

  <div id="secret" class="secret-box handwriting">
    Я очень сильно вас люблю! Вы — лучшая семья на свете! 💖<br>Ваш Билол.
  </div>
</div>

<script>
  function showSecret() {
    const box = document.getElementById('secret');
    if (box.style.display === 'block') {
      box.style.display = 'none';
    } else {
      box.style.display = 'block';
      const colors = ['#ff6b6b','#feca57','#48dbfb','#ff9ff3','#1dd1a1','#a29bfe'];
      for (let i = 0; i < 80; i++) {
        setTimeout(() => {
          const c = document.createElement('div');
          c.style.cssText = `position:fixed;top:-20px;left:${Math.random()*100}vw;
            width:${8+Math.random()*8}px;height:${8+Math.random()*8}px;
            background:${colors[Math.floor(Math.random()*colors.length)]};
            border-radius:${Math.random()>.5?'50%':'0'};pointer-events:none;z-index:999;
            animation:fall ${3+Math.random()*3}s linear forwards;`;
          document.body.appendChild(c);
          setTimeout(()=>c.remove(), 6000);
        }, i * 30);
      }
      const s = document.createElement('style');
      s.textContent = '@keyframes fall{to{transform:translateY(110vh) rotate(720deg);opacity:0}}';
      document.head.appendChild(s);
    }
  }
</script>
</body></html>
"""


# ============================================================
#  МАРШРУТЫ
# ============================================================

@app.route("/")
def index():
    return render_template_string(INDEX_HTML, members=MEMBERS)


@app.route("/member/<slug>")
def member(slug):
    person = next((m for m in MEMBERS if m["slug"] == slug), None)
    if not person:
        abort(404)
    idx = MEMBERS.index(person)
    next_person = MEMBERS[idx + 1] if idx + 1 < len(MEMBERS) else None
    return render_template_string(MEMBER_HTML, person=person, next_person=next_person)


@app.route("/parents")
def parents():
    return render_template_string(PARENTS_HTML)


@app.route("/moments")
def moments():
    return render_template_string(MOMENTS_HTML, moments=MOMENTS)


@app.route("/finale")
def finale():
    return render_template_string(FINALE_HTML, family=FAMILY)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)