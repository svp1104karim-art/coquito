import streamlit as st

st.set_page_config(page_title="Matematicas Interactivas", page_icon="🧮", layout="wide")

# Hide Streamlit default elements
st.markdown("""
<style>
    #MainMenu, header, footer {visibility: hidden;}
    .block-container {padding-top: 0; padding-bottom: 0;}
    .stDeployButton {display: none;}
</style>
""", unsafe_allow_html=True)

HTML_APP = r"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Matematicas Interactivas</title>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
:root {
    --primary:#6C63FF;--primary-dark:#5A52D5;--primary-light:#8B85FF;
    --secondary:#FF6B6B;--success:#00C9A7;--warning:#FFD93D;--danger:#FF6B6B;
    --bg-dark:#0F0E17;--bg-card:#1A1932;--bg-card-hover:#232148;
    --text:#FFFFFE;--text-muted:#A7A9BE;
    --sumar:#6C63FF;--restar:#FF6B6B;--multiplicar:#FFD93D;--dividir:#00C9A7;
    --radius:20px;
}
*{margin:0;padding:0;box-sizing:border-box;}
body{font-family:'Nunito',sans-serif;background:var(--bg-dark);color:var(--text);min-height:100vh;overflow-x:hidden;}
.hidden{display:none!important;}

#particles-bg{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:0;overflow:hidden;}
.particle{position:absolute;border-radius:50%;animation:float linear infinite;opacity:0.15;}
@keyframes float{0%{transform:translateY(100vh) rotate(0deg);opacity:0}10%{opacity:.15}90%{opacity:.15}100%{transform:translateY(-10vh) rotate(720deg);opacity:0}}

.splash{position:fixed;top:0;left:0;width:100%;height:100%;display:flex;align-items:center;justify-content:center;z-index:1000;background:linear-gradient(135deg,#0F0E17 0%,#1A1932 50%,#2E1065 100%);transition:opacity .6s,transform .6s;}
.splash.hidden{opacity:0;transform:scale(1.1);pointer-events:none;}
.splash-content{text-align:center;z-index:2;}
.splash-icon{font-size:100px;animation:bounce 2s ease-in-out infinite;filter:drop-shadow(0 0 30px rgba(108,99,255,.5));}
@keyframes bounce{0%,100%{transform:translateY(0)}50%{transform:translateY(-20px)}}
.splash h1{font-size:3rem;font-weight:900;margin:20px 0 10px;letter-spacing:-1px;}
.splash .highlight{background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.splash p{font-size:1.2rem;color:var(--text-muted);margin-bottom:40px;}
.splash-shapes{position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none;}
.shape{position:absolute;font-size:3rem;font-weight:900;opacity:.1;animation:floatShape 8s ease-in-out infinite;}
.shape-1{top:10%;left:10%;color:var(--sumar);animation-delay:0s;}
.shape-2{top:20%;right:15%;color:var(--restar);animation-delay:1s;}
.shape-3{bottom:30%;left:20%;color:var(--multiplicar);animation-delay:2s;}
.shape-4{bottom:15%;right:10%;color:var(--dividir);animation-delay:3s;}
.shape-5{top:50%;left:50%;color:var(--primary);animation-delay:4s;}
@keyframes floatShape{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-30px) rotate(15deg)}}

.btn-primary{display:inline-flex;align-items:center;gap:10px;padding:16px 40px;font-size:1.2rem;font-weight:700;font-family:inherit;border:none;border-radius:50px;background:linear-gradient(135deg,var(--primary),var(--primary-dark));color:#fff;cursor:pointer;transition:all .3s;box-shadow:0 4px 20px rgba(108,99,255,.4);}
.btn-primary:hover{transform:translateY(-3px) scale(1.03);box-shadow:0 8px 30px rgba(108,99,255,.6);}
.btn-primary:active{transform:translateY(0) scale(.98);}
.btn-large{padding:20px 50px;font-size:1.4rem;}
.btn-secondary{display:inline-flex;align-items:center;gap:10px;padding:14px 30px;font-size:1.1rem;font-weight:700;font-family:inherit;border:2px solid var(--primary);border-radius:50px;background:transparent;color:var(--primary-light);cursor:pointer;transition:all .3s;}
.btn-secondary:hover{background:var(--primary);color:#fff;transform:translateY(-2px);}
.btn-back{position:absolute;top:20px;left:20px;padding:10px 20px;font-size:1rem;font-weight:700;font-family:inherit;border:none;border-radius:12px;background:var(--bg-card);color:var(--text);cursor:pointer;z-index:10;transition:all .3s;}
.btn-back:hover{background:var(--bg-card-hover);transform:translateX(-3px);}

.header{display:flex;align-items:center;justify-content:space-between;padding:15px 30px;background:rgba(26,25,50,.9);backdrop-filter:blur(20px);border-bottom:1px solid rgba(255,255,255,.05);position:sticky;top:0;z-index:100;}
.logo{font-size:1.5rem;font-weight:900;}
.logo .highlight{color:var(--primary);}
.streak-badge{display:flex;align-items:center;gap:6px;padding:8px 20px;background:linear-gradient(135deg,rgba(255,107,107,.2),rgba(255,217,61,.2));border:1px solid rgba(255,107,107,.3);border-radius:50px;font-weight:700;font-size:1rem;}
.streak-fire{font-size:1.3rem;animation:pulse 1s infinite;}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.2)}}
.xp-display{display:flex;align-items:center;gap:6px;padding:8px 16px;background:rgba(255,217,61,.15);border-radius:50px;font-weight:700;color:var(--warning);}
.level-badge{padding:6px 14px;background:linear-gradient(135deg,var(--primary),#8B5CF6);border-radius:50px;font-weight:800;font-size:.9rem;}
.header-right{display:flex;align-items:center;gap:12px;}

.dashboard{max-width:1100px;margin:0 auto;padding:30px 20px;position:relative;z-index:1;}
.welcome-card{text-align:center;padding:40px;background:linear-gradient(135deg,rgba(108,99,255,.15),rgba(139,92,246,.1));border:1px solid rgba(108,99,255,.2);border-radius:var(--radius);margin-bottom:30px;animation:fadeInUp .6s ease;}
.welcome-card h2{font-size:1.8rem;font-weight:800;}
.welcome-card p{color:var(--text-muted);margin-top:8px;font-size:1.1rem;}
.stats-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:40px;animation:fadeInUp .6s ease .1s both;}
.stat-card{padding:20px;background:var(--bg-card);border-radius:16px;text-align:center;transition:all .3s;border:1px solid rgba(255,255,255,.05);}
.stat-card:hover{transform:translateY(-4px);background:var(--bg-card-hover);}
.stat-icon{font-size:2rem;margin-bottom:8px;}
.stat-value{font-size:1.8rem;font-weight:900;}
.stat-label{color:var(--text-muted);font-size:.85rem;margin-top:4px;}
.section-title{text-align:center;font-size:1.4rem;font-weight:800;margin-bottom:20px;animation:fadeInUp .6s ease .2s both;}
.operations-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-bottom:40px;animation:fadeInUp .6s ease .3s both;}
.operation-card{position:relative;padding:30px 20px;background:var(--bg-card);border:2px solid transparent;border-radius:var(--radius);cursor:pointer;transition:all .4s;text-align:center;font-family:inherit;color:var(--text);overflow:hidden;}
.op-bg-icon{position:absolute;top:-10px;right:-10px;font-size:6rem;font-weight:900;opacity:.05;transition:all .4s;}
.operation-card:hover .op-bg-icon{opacity:.15;transform:scale(1.2) rotate(10deg);}
.operation-card:hover{transform:translateY(-8px);}
.op-sumar:hover{border-color:var(--sumar);box-shadow:0 8px 30px rgba(108,99,255,.3);}
.op-restar:hover{border-color:var(--restar);box-shadow:0 8px 30px rgba(255,107,107,.3);}
.op-multiplicar:hover{border-color:var(--multiplicar);box-shadow:0 8px 30px rgba(255,217,61,.3);}
.op-dividir:hover{border-color:var(--dividir);box-shadow:0 8px 30px rgba(0,201,167,.3);}
.op-emoji{font-size:3rem;margin-bottom:12px;}
.operation-card h3{font-size:1.2rem;font-weight:800;margin-bottom:6px;}
.operation-card p{color:var(--text-muted);font-size:.85rem;}
.op-progress{margin-top:16px;}
.progress-bar{height:6px;background:rgba(255,255,255,.1);border-radius:10px;overflow:hidden;margin-bottom:4px;}
.progress-fill{height:100%;border-radius:10px;transition:width .5s ease;}
.op-sumar .progress-fill{background:var(--sumar);}
.op-restar .progress-fill{background:var(--restar);}
.op-multiplicar .progress-fill{background:var(--multiplicar);}
.op-dividir .progress-fill{background:var(--dividir);}
.progress-text{font-size:.75rem;color:var(--text-muted);}

.difficulty-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;animation:fadeInUp .5s ease;}
.diff-card{padding:30px 20px;background:var(--bg-card);border:2px solid transparent;border-radius:var(--radius);cursor:pointer;transition:all .3s;text-align:center;font-family:inherit;color:var(--text);}
.diff-card:hover{transform:translateY(-5px);}
.diff-easy:hover{border-color:var(--success);box-shadow:0 8px 30px rgba(0,201,167,.3);}
.diff-medium:hover{border-color:var(--warning);box-shadow:0 8px 30px rgba(255,217,61,.3);}
.diff-hard:hover{border-color:var(--danger);box-shadow:0 8px 30px rgba(255,107,107,.3);}
.diff-stars{font-size:2rem;margin-bottom:10px;}
.diff-card h4{font-size:1.3rem;font-weight:800;margin-bottom:6px;}
.diff-card p{color:var(--text-muted);font-size:.9rem;}

.game-screen{max-width:700px;margin:0 auto;padding:30px 20px;position:relative;z-index:1;}
.game-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;}
.game-info{display:flex;align-items:center;gap:10px;}
.game-op-badge{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;background:var(--primary);border-radius:12px;font-size:1.3rem;font-weight:900;}
.game-diff-badge{padding:4px 12px;background:rgba(255,255,255,.1);border-radius:8px;font-size:.85rem;font-weight:600;}
.game-progress-info{font-weight:700;color:var(--text-muted);}
.progress-bar-game{height:8px;background:rgba(255,255,255,.1);border-radius:10px;overflow:hidden;margin-bottom:40px;}
.progress-fill-game{height:100%;background:linear-gradient(90deg,var(--primary),var(--primary-light));border-radius:10px;transition:width .5s ease;width:0;}
.problem-card{background:var(--bg-card);border-radius:var(--radius);padding:50px 30px;text-align:center;margin-bottom:30px;border:1px solid rgba(255,255,255,.05);animation:popIn .4s ease;}
@keyframes popIn{0%{transform:scale(.8);opacity:0}100%{transform:scale(1);opacity:1}}
.problem-visual{font-size:2.5rem;margin-bottom:20px;line-height:1.6;min-height:80px;}
.problem-text{display:flex;align-items:center;justify-content:center;gap:15px;flex-wrap:wrap;}
.num-a,.num-b{font-size:3.5rem;font-weight:900;background:linear-gradient(135deg,var(--primary-light),var(--primary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.op-symbol{font-size:2.5rem;font-weight:900;color:var(--warning);}
.equals{font-size:2.5rem;font-weight:900;color:var(--text-muted);}
.question-mark{font-size:3.5rem;font-weight:900;color:var(--secondary);animation:pulse 1.5s infinite;}
.answer-section{text-align:center;}
.input-group{display:flex;justify-content:center;gap:12px;margin-bottom:20px;}
.answer-input{width:200px;padding:18px 24px;font-size:2rem;font-weight:800;font-family:inherit;text-align:center;background:var(--bg-card);border:3px solid rgba(255,255,255,.1);border-radius:16px;color:var(--text);outline:none;transition:all .3s;-moz-appearance:textfield;}
.answer-input::-webkit-inner-spin-button,.answer-input::-webkit-outer-spin-button{-webkit-appearance:none;margin:0;}
.answer-input:focus{border-color:var(--primary);box-shadow:0 0 20px rgba(108,99,255,.3);}
.btn-check{width:64px;height:64px;font-size:1.5rem;border:none;border-radius:16px;background:linear-gradient(135deg,var(--success),#00A88A);color:#fff;cursor:pointer;transition:all .3s;font-family:inherit;}
.btn-check:hover{transform:scale(1.1);box-shadow:0 4px 20px rgba(0,201,167,.4);}
.btn-hint{padding:10px 24px;font-size:1rem;font-weight:600;font-family:inherit;border:1px solid rgba(255,217,61,.3);border-radius:12px;background:rgba(255,217,61,.1);color:var(--warning);cursor:pointer;transition:all .3s;}
.btn-hint:hover{background:rgba(255,217,61,.2);}
.hint-box{margin-top:16px;padding:20px;background:rgba(255,217,61,.1);border:1px solid rgba(255,217,61,.2);border-radius:12px;font-size:1.1rem;text-align:center;animation:fadeInUp .3s ease;}

.feedback-overlay{position:fixed;top:0;left:0;width:100%;height:100%;display:flex;align-items:center;justify-content:center;z-index:200;background:rgba(0,0,0,.6);backdrop-filter:blur(8px);animation:fadeIn .3s ease;}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
.feedback-card{background:var(--bg-card);border-radius:var(--radius);padding:40px 50px;text-align:center;animation:popIn .4s ease;max-width:420px;width:90%;}
.feedback-icon{font-size:4rem;margin-bottom:12px;}
.feedback-card h2{font-size:1.6rem;font-weight:800;margin-bottom:8px;}
.feedback-card p{color:var(--text-muted);margin-bottom:12px;}
.feedback-xp{font-size:1.4rem;font-weight:900;color:var(--warning);margin-bottom:20px;animation:popIn .5s ease .2s both;}

.results-overlay{position:fixed;top:0;left:0;width:100%;height:100%;display:flex;align-items:center;justify-content:center;z-index:200;background:rgba(0,0,0,.7);backdrop-filter:blur(10px);}
.results-card{background:var(--bg-card);border-radius:var(--radius);padding:50px;text-align:center;animation:popIn .5s ease;max-width:500px;width:90%;}
.results-trophy{font-size:5rem;margin-bottom:12px;}
.results-card h2{font-size:1.8rem;font-weight:900;margin-bottom:16px;}
.results-score{font-size:3rem;font-weight:900;background:linear-gradient(135deg,var(--primary),var(--success));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;margin-bottom:8px;}
.results-message{color:var(--text-muted);font-size:1.1rem;margin-bottom:16px;}
.results-xp-total{font-size:1.3rem;font-weight:800;color:var(--warning);margin-bottom:12px;}
.results-stars{font-size:2.5rem;margin-bottom:24px;}
.results-actions{display:flex;gap:16px;justify-content:center;flex-wrap:wrap;}

@keyframes fadeInUp{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
@keyframes shake{0%,100%{transform:translateX(0)}20%,60%{transform:translateX(-8px)}40%,80%{transform:translateX(8px)}}
.shake{animation:shake .4s ease;}
@keyframes confetti{0%{transform:translateY(0) rotate(0);opacity:1}100%{transform:translateY(-200px) rotate(720deg);opacity:0}}
.confetti-piece{position:fixed;width:10px;height:10px;border-radius:2px;z-index:300;animation:confetti 1s ease forwards;pointer-events:none;}

@media(max-width:768px){
    .splash h1{font-size:2rem}.stats-grid{grid-template-columns:repeat(2,1fr)}.operations-grid{grid-template-columns:repeat(2,1fr)}.difficulty-grid{grid-template-columns:1fr}.num-a,.num-b{font-size:2.5rem}.problem-text{gap:10px}.header{padding:12px 16px;flex-wrap:wrap;gap:10px}
}
@media(max-width:480px){.operations-grid{grid-template-columns:1fr}.stats-grid{grid-template-columns:repeat(2,1fr)}.welcome-card{padding:25px}}
</style>
</head>
<body>
<div id="particles-bg"></div>

<div id="splash" class="splash active">
    <div class="splash-content">
        <div class="splash-icon">&#x1F9EE;</div>
        <h1>Matematicas <span class="highlight">Interactivas</span></h1>
        <p>Aprende sumas, restas, multiplicaciones y divisiones jugando</p>
        <button class="btn-primary btn-large" onclick="enterApp()">
            <span>Comenzar a Aprender</span>
            <span>&#x1F680;</span>
        </button>
    </div>
    <div class="splash-shapes">
        <div class="shape shape-1">+</div>
        <div class="shape shape-2">-</div>
        <div class="shape shape-3">x</div>
        <div class="shape shape-4">/</div>
        <div class="shape shape-5">=</div>
    </div>
</div>

<div id="app" class="app hidden">
    <header class="header">
        <div class="header-left"><h1 class="logo">&#x1F9EE; Mate<span class="highlight">X</span></h1></div>
        <div class="header-center">
            <div class="streak-badge" id="streakBadge">
                <span class="streak-fire">&#x1F525;</span>
                <span id="streakCount">0</span>
                <span class="streak-text">racha</span>
            </div>
        </div>
        <div class="header-right">
            <div class="xp-display"><span>&#x2B50;</span> <span id="totalXP">0</span> XP</div>
            <div class="level-badge">Nivel <span id="currentLevel">1</span></div>
        </div>
    </header>

    <div id="dashboard" class="dashboard">
        <div class="welcome-card">
            <h2>Hola, <span class="highlight" id="playerName">Explorador</span>! &#x1F44B;</h2>
            <p>Elige una operacion para practicar</p>
        </div>
        <div class="stats-grid">
            <div class="stat-card"><div class="stat-icon">&#x2705;</div><div class="stat-value" id="statCorrect">0</div><div class="stat-label">Correctas</div></div>
            <div class="stat-card"><div class="stat-icon">&#x274C;</div><div class="stat-value" id="statWrong">0</div><div class="stat-label">Incorrectas</div></div>
            <div class="stat-card"><div class="stat-icon">&#x1F3AF;</div><div class="stat-value" id="statAccuracy">0%</div><div class="stat-label">Precision</div></div>
            <div class="stat-card"><div class="stat-icon">&#x1F525;</div><div class="stat-value" id="statBestStreak">0</div><div class="stat-label">Mejor Racha</div></div>
        </div>
        <h3 class="section-title">Elige tu Operacion</h3>
        <div class="operations-grid">
            <button class="operation-card op-sumar" onclick="selectOperation('suma')"><div class="op-bg-icon">+</div><div class="op-emoji">&#x2795;</div><h3>Sumar</h3><p>Aprende a sumar numeros</p><div class="op-progress"><div class="progress-bar"><div class="progress-fill" id="progSuma" style="width:0%"></div></div><span class="progress-text" id="progSumaText">0%</span></div></button>
            <button class="operation-card op-restar" onclick="selectOperation('resta')"><div class="op-bg-icon">-</div><div class="op-emoji">&#x2796;</div><h3>Restar</h3><p>Aprende a restar numeros</p><div class="op-progress"><div class="progress-bar"><div class="progress-fill" id="progResta" style="width:0%"></div></div><span class="progress-text" id="progRestaText">0%</span></div></button>
            <button class="operation-card op-multiplicar" onclick="selectOperation('multiplicacion')"><div class="op-bg-icon">x</div><div class="op-emoji">&#x2716;</div><h3>Multiplicar</h3><p>Aprende a multiplicar</p><div class="op-progress"><div class="progress-bar"><div class="progress-fill" id="progMultiplicacion" style="width:0%"></div></div><span class="progress-text" id="progMultiplicacionText">0%</span></div></button>
            <button class="operation-card op-dividir" onclick="selectOperation('division')"><div class="op-bg-icon">/</div><div class="op-emoji">&#x2797;</div><h3>Dividir</h3><p>Aprende a dividir</p><div class="op-progress"><div class="progress-bar"><div class="progress-fill" id="progDivision" style="width:0%"></div></div><span class="progress-text" id="progDivisionText">0%</span></div></button>
        </div>
        <h3 class="section-title" id="difficultyTitle" style="display:none">Elige la Dificultad</h3>
        <div id="difficultySelector" class="difficulty-grid" style="display:none">
            <button class="diff-card diff-easy" onclick="selectDifficulty(1)"><div class="diff-stars">&#x2B50;</div><h4>Facil</h4><p>Numeros del 1 al 10</p></button>
            <button class="diff-card diff-medium" onclick="selectDifficulty(2)"><div class="diff-stars">&#x2B50;&#x2B50;</div><h4>Normal</h4><p>Numeros del 10 al 50</p></button>
            <button class="diff-card diff-hard" onclick="selectDifficulty(3)"><div class="diff-stars">&#x2B50;&#x2B50;&#x2B50;</div><h4>Avanzado</h4><p>Numeros del 50 al 200</p></button>
        </div>
    </div>

    <div id="gameScreen" class="game-screen hidden">
        <button class="btn-back" onclick="backToDashboard()">&#x2B05; Volver</button>
        <div class="game-header">
            <div class="game-info">
                <span class="game-op-badge" id="gameOpBadge">+</span>
                <span id="gameOpName">Sumar</span>
                <span class="game-diff-badge" id="gameDiffBadge">Facil</span>
            </div>
            <div class="game-progress-info"><span id="gameQuestionNum">1</span> / <span id="gameTotalQuestions">10</span></div>
        </div>
        <div class="progress-bar-game"><div class="progress-fill-game" id="gameProgressBar"></div></div>
        <div class="problem-card" id="problemCard">
            <div class="problem-visual" id="problemVisual"></div>
            <div class="problem-text">
                <span class="num-a" id="numA">5</span>
                <span class="op-symbol" id="opSymbol">+</span>
                <span class="num-b" id="numB">3</span>
                <span class="equals">=</span>
                <span class="question-mark">?</span>
            </div>
        </div>
        <div class="answer-section">
            <div class="input-group">
                <input type="number" id="answerInput" class="answer-input" placeholder="?" autocomplete="off" onkeydown="if(event.key==='Enter')submitAnswer()">
                <button class="btn-check" onclick="submitAnswer()">&#x2714;</button>
            </div>
            <div class="hint-section" id="hintSection" style="display:none"><div class="hint-box" id="hintBox"></div></div>
            <button class="btn-hint" id="btnHint" onclick="showHint()">&#x1F4A1; Pista</button>
        </div>
        <div class="feedback-overlay hidden" id="feedbackOverlay">
            <div class="feedback-card">
                <div class="feedback-icon" id="feedbackIcon">&#x1F389;</div>
                <h2 id="feedbackTitle">Excelente!</h2>
                <p id="feedbackMessage">Respuesta correcta!</p>
                <div class="feedback-xp" id="feedbackXP">+10 XP</div>
                <button class="btn-primary" id="btnNext" onclick="nextProblem()">Siguiente &#x27A1;</button>
            </div>
        </div>
        <div class="results-overlay hidden" id="resultsOverlay">
            <div class="results-card">
                <div class="results-trophy">&#x1F3C6;</div>
                <h2>Resultado Final</h2>
                <div class="results-score" id="resultsScore">8/10</div>
                <div class="results-message" id="resultsMessage">Excelente trabajo!</div>
                <div class="results-xp-total" id="resultsXP">+80 XP ganados</div>
                <div class="results-stars" id="resultsStars"></div>
                <div class="results-actions">
                    <button class="btn-primary" onclick="playAgain()">&#x1F504; Jugar de Nuevo</button>
                    <button class="btn-secondary" onclick="backToDashboard()">&#x1F3E0; Menu Principal</button>
                </div>
            </div>
        </div>
    </div>
</div>

<script>
const SoundFX={ctx:null,init(){if(!this.ctx)this.ctx=new(window.AudioContext||window.webkitAudioContext)()},play(t){this.init();const c=this.ctx,n=c.currentTime;switch(t){case'correct':this._c(c,n);break;case'wrong':this._w(c,n);break;case'click':this._k(c,n);break;case'levelup':this._l(c,n);break;case'streak':this._s(c,n);break;case'finish':this._f(c,n);break;case'hint':this._h(c,n);break;case'start':this._t(c,n);break}},_o(c,f,s,d,tp='sine',g=.3){const o=c.createOscillator(),a=c.createGain();o.type=tp;o.frequency.value=f;a.gain.setValueAtTime(g,s);a.gain.exponentialRampToValueAtTime(.001,s+d);o.connect(a);a.connect(c.destination);o.start(s);o.stop(s+d)},_c(c,n){this._o(c,523,n,.15,'sine',.25);this._o(c,659,n+.1,.15,'sine',.25);this._o(c,784,n+.2,.3,'sine',.3)},_w(c,n){this._o(c,300,n,.2,'sawtooth',.15);this._o(c,250,n+.15,.3,'sawtooth',.15)},_k(c,n){this._o(c,800,n,.05,'sine',.15)},_l(c,n){[523,587,659,698,784,880,988,1047].forEach((f,i)=>this._o(c,f,n+i*.08,.2,'sine',.2))},_s(c,n){this._o(c,660,n,.1,'sine',.2);this._o(c,880,n+.1,.1,'sine',.2);this._o(c,1100,n+.2,.25,'sine',.25)},_f(c,n){[523,659,784,1047,784,1047,1319].forEach((f,i)=>this._o(c,f,n+i*.12,.25,'sine',.2))},_h(c,n){this._o(c,440,n,.1,'triangle',.2);this._o(c,550,n+.1,.15,'triangle',.2)},_t(c,n){this._o(c,400,n,.15,'sine',.2);this._o(c,600,n+.15,.15,'sine',.2);this._o(c,800,n+.3,.25,'sine',.25)}};

let state={operation:null,difficulty:1,currentProblem:null,questionNum:0,totalQuestions:10,correct:0,wrong:0,streak:0,bestStreak:0,totalCorrect:0,totalWrong:0,xp:0,level:1,hintUsed:false,stats:{suma:{correct:0,total:0},resta:{correct:0,total:0},multiplicacion:{correct:0,total:0},division:{correct:0,total:0}}};

function enterApp(){SoundFX.play('start');document.getElementById('splash').classList.add('hidden');setTimeout(()=>{document.getElementById('app').classList.remove('hidden');createParticles();updateDashboard()},600)}

function createParticles(){const bg=document.getElementById('particles-bg');const cols=['#6C63FF','#FF6B6B','#FFD93D','#00C9A7','#8B5CF6'];const syms=['+','-','x','/','=','1','2','3','4','5'];for(let i=0;i<30;i++){const p=document.createElement('div');p.className='particle';const sz=Math.random()*20+8;p.style.width=sz+'px';p.style.height=sz+'px';p.style.left=Math.random()*100+'%';p.style.background=cols[Math.floor(Math.random()*cols.length)];p.style.animationDuration=(Math.random()*15+10)+'s';p.style.animationDelay=(Math.random()*10)+'s';if(Math.random()>.5){p.textContent=syms[Math.floor(Math.random()*syms.length)];p.style.display='flex';p.style.alignItems='center';p.style.justifyContent='center';p.style.fontSize=(sz*.6)+'px';p.style.fontWeight='900';p.style.color='white';p.style.background='transparent'}bg.appendChild(p)}}

function updateDashboard(){const t=state.totalCorrect+state.totalWrong;document.getElementById('statCorrect').textContent=state.totalCorrect;document.getElementById('statWrong').textContent=state.totalWrong;document.getElementById('statAccuracy').textContent=t>0?Math.round(state.totalCorrect/t*100)+'%':'0%';document.getElementById('statBestStreak').textContent=state.bestStreak;document.getElementById('totalXP').textContent=state.xp;document.getElementById('currentLevel').textContent=state.level;document.getElementById('streakCount').textContent=state.streak;Object.keys(state.stats).forEach(op=>{const s=state.stats[op];const p=s.total>0?Math.round(s.correct/s.total*100):0;const c=op.charAt(0).toUpperCase()+op.slice(1);document.getElementById('prog'+c).style.width=p+'%';document.getElementById('prog'+c+'Text').textContent=p+'%'})}

function selectOperation(op){SoundFX.play('click');state.operation=op;document.getElementById('difficultyTitle').style.display='block';document.getElementById('difficultySelector').style.display='grid';document.getElementById('difficultySelector').scrollIntoView({behavior:'smooth',block:'center'})}

function selectDifficulty(d){SoundFX.play('click');state.difficulty=d;startGame()}

function startGame(){SoundFX.play('start');state.questionNum=0;state.correct=0;state.wrong=0;state.streak=0;const dn={1:'Facil',2:'Normal',3:'Avanzado'};const on={suma:'Sumar',resta:'Restar',multiplicacion:'Multiplicar',division:'Dividir'};const os={suma:'+',resta:'-',multiplicacion:'x',division:'/'};const oc={suma:'#6C63FF',resta:'#FF6B6B',multiplicacion:'#FFD93D',division:'#00C9A7'};document.getElementById('gameOpBadge').textContent=os[state.operation];document.getElementById('gameOpBadge').style.background=oc[state.operation];document.getElementById('gameOpName').textContent=on[state.operation];document.getElementById('gameDiffBadge').textContent=dn[state.difficulty];document.getElementById('gameTotalQuestions').textContent=state.totalQuestions;document.getElementById('dashboard').classList.add('hidden');document.getElementById('gameScreen').classList.remove('hidden');document.getElementById('resultsOverlay').classList.add('hidden');loadProblem()}

function loadProblem(){state.hintUsed=false;document.getElementById('hintSection').style.display='none';generateLocalProblem()}

function randInt(a,b){return Math.floor(Math.random()*(b-a+1))+a}

function generateLocalProblem(){const op=state.operation,d=state.difficulty;let a,b,answer,symbol;if(d===1){a=randInt(1,10);b=randInt(1,10)}else if(d===2){a=randInt(10,50);b=randInt(10,50)}else{a=randInt(50,200);b=randInt(50,200)}if(op==='suma'){answer=a+b;symbol='+'}else if(op==='resta'){if(a<b)[a,b]=[b,a];answer=a-b;symbol='-'}else if(op==='multiplicacion'){a=randInt(2,12);b=randInt(2,12);answer=a*b;symbol='x'}else{b=randInt(1,12);answer=randInt(1,12);a=b*answer;symbol='/'}state.currentProblem={a,b,operation:op,symbol,answer,difficulty:d};state.questionNum++;document.getElementById('gameQuestionNum').textContent=state.questionNum;document.getElementById('numA').textContent=a;document.getElementById('numB').textContent=b;document.getElementById('opSymbol').textContent=symbol;document.getElementById('answerInput').value='';document.getElementById('answerInput').focus();document.getElementById('gameProgressBar').style.width=((state.questionNum-1)/state.totalQuestions*100)+'%';generateVisualHint(state.currentProblem)}

function generateVisualHint(p){const v=document.getElementById('problemVisual'),op=p.operation;if(op==='suma'&&p.difficulty<=2){let h='';for(let i=0;i<p.a;i++)h+='<span>&#x1F7E6;</span>';h+='<span style="margin:0 8px;font-size:1.5rem;color:#FFD93D">+</span>';for(let i=0;i<p.b;i++)h+='<span>&#x1F7E5;</span>';v.innerHTML=h}else if(op==='resta'&&p.difficulty<=2){let h='';for(let i=0;i<p.a;i++)h+='<span>&#x1F7E6;</span>';h+='<br><span style="font-size:1rem;color:#FF6B6B">Quita '+p.b+'</span>';v.innerHTML=h}else if(op==='multiplicacion'&&p.difficulty<=1){let h='';for(let r=0;r<p.b;r++){for(let c=0;c<p.a;c++)h+='<span>&#x1F7E9;</span>';h+='<br>'}v.innerHTML=h}else{const e={suma:'&#x2795;',resta:'&#x2796;',multiplicacion:'&#x2716;',division:'&#x2797;'};v.innerHTML='<span style="font-size:2rem">'+(e[op]||'&#x1F522;')+'</span>'}}

function submitAnswer(){const inp=document.getElementById('answerInput'),v=inp.value.trim();if(v==='')return;SoundFX.play('click');const correct=parseInt(v)===state.currentProblem.answer;handleAnswer(correct)}

function handleAnswer(ok){const card=document.getElementById('problemCard');if(ok){SoundFX.play('correct');state.correct++;state.totalCorrect++;state.streak++;if(state.streak>state.bestStreak)state.bestStreak=state.streak;state.stats[state.operation].correct++;state.stats[state.operation].total++;let xp=10;if(state.difficulty===2)xp=15;if(state.difficulty===3)xp=25;if(state.streak>=5)xp+=5;if(state.hintUsed)xp=Math.floor(xp/2);state.xp+=xp;if(state.streak%5===0&&state.streak>0)SoundFX.play('streak');const nl=Math.floor(state.xp/100)+1;if(nl>state.level){state.level=nl;SoundFX.play('levelup');showFeedback(true,xp,'levelup')}else showFeedback(true,xp);createConfetti()}else{SoundFX.play('wrong');card.classList.add('shake');setTimeout(()=>card.classList.remove('shake'),400);state.wrong++;state.totalWrong++;state.streak=0;state.stats[state.operation].total++;showFeedback(false,0)}updateDashboard()}

function showFeedback(ok,xp,type){document.getElementById('feedbackOverlay').classList.remove('hidden');if(ok){const ms=[['Excelente!','Respuesta correcta, sigue asi!'],['Genial!','Muy bien, eres un genio!'],['Perfecto!','No te detengas!'],['Fantastico!','Lo estas haciendo increible!'],['Brillante!','Eres una estrella de las matematicas!']];const[t,m]=ms[Math.floor(Math.random()*ms.length)];document.getElementById('feedbackTitle').textContent=t;document.getElementById('feedbackMessage').textContent=m;document.getElementById('feedbackIcon').textContent=type==='levelup'?'&#x1F38A;':'&#x1F389;';document.getElementById('feedbackXP').textContent='+'+xp+' XP';document.getElementById('feedbackXP').style.display='block'}else{document.getElementById('feedbackTitle').textContent='Intenta de nuevo!';document.getElementById('feedbackMessage').textContent='La respuesta correcta era: '+state.currentProblem.answer;document.getElementById('feedbackIcon').textContent='&#x1F4AA;';document.getElementById('feedbackXP').style.display='none'}const btn=document.getElementById('btnNext');if(state.questionNum>=state.totalQuestions){btn.textContent='Ver Resultados &#x1F3C6;';btn.onclick=showResults}else{btn.textContent='Siguiente &#x27A1;';btn.onclick=nextProblem}}

function nextProblem(){SoundFX.play('click');document.getElementById('feedbackOverlay').classList.add('hidden');loadProblem()}

function showHint(){SoundFX.play('hint');const p=state.currentProblem;let h='';if(p.operation==='suma')h='Puedes contar: '+p.a+' + '+p.b+' = empieza en '+p.a+' y cuenta '+p.b+' mas';else if(p.operation==='resta')h='Empieza en '+p.a+' y quita '+p.b+'. Piensa: '+p.a+' - '+p.b+' = ?';else if(p.operation==='multiplicacion')h=p.a+' x '+p.b+' es como sumar '+p.a+', '+p.b+' veces. '+p.a+' + '+p.a+'...';else h='Pensalo al reves: '+p.b+' x ? = '+p.a+'. Que numero multiplicado por '+p.b+' da '+p.a+'?';document.getElementById('hintBox').textContent=h;document.getElementById('hintSection').style.display='block';state.hintUsed=true;document.getElementById('btnHint').style.display='none'}

function showResults(){SoundFX.play('finish');document.getElementById('feedbackOverlay').classList.add('hidden');document.getElementById('resultsOverlay').classList.remove('hidden');document.getElementById('resultsScore').textContent=state.correct+'/'+state.totalQuestions;const p=Math.round(state.correct/state.totalQuestions*100);let m,s;if(p>=90){m='Eres un genio de las matematicas!';s='&#x2B50;&#x2B50;&#x2B50;'}else if(p>=70){m='Muy buen trabajo, sigue practicando!';s='&#x2B50;&#x2B50;'}else if(p>=50){m='Buen intento, practica mas!';s='&#x2B50;'}else{m='No te rindas, la practica hace al maestro!';s='&#x1F4AA;'}document.getElementById('resultsMessage').textContent=m;document.getElementById('resultsXP').textContent='+'+(state.correct*10)+' XP ganados';document.getElementById('resultsStars').textContent=s;createConfetti()}

function playAgain(){SoundFX.play('click');document.getElementById('resultsOverlay').classList.add('hidden');startGame()}

function backToDashboard(){SoundFX.play('click');document.getElementById('resultsOverlay').classList.add('hidden');document.getElementById('feedbackOverlay').classList.add('hidden');document.getElementById('gameScreen').classList.add('hidden');document.getElementById('dashboard').classList.remove('hidden');document.getElementById('difficultyTitle').style.display='none';document.getElementById('difficultySelector').style.display='none';document.getElementById('btnHint').style.display='block';updateDashboard()}

function createConfetti(){const cols=['#6C63FF','#FF6B6B','#FFD93D','#00C9A7','#8B5CF6','#FF8C42'];for(let i=0;i<40;i++){const p=document.createElement('div');p.className='confetti-piece';p.style.left=Math.random()*100+'vw';p.style.top=Math.random()*50+50+'vh';p.style.background=cols[Math.floor(Math.random()*cols.length)];p.style.animationDuration=(Math.random()*1+.5)+'s';p.style.animationDelay=(Math.random()*.5)+'s';p.style.width=(Math.random()*8+5)+'px';p.style.height=(Math.random()*8+5)+'px';p.style.borderRadius=Math.random()>.5?'50%':'2px';document.body.appendChild(p);setTimeout(()=>p.remove(),2000)}}
</script>
</body>
</html>
"""

st.components.v1.html(HTML_APP, height=800, scrolling=True)
