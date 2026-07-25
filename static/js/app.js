let state = {
    operation: null,
    difficulty: 1,
    currentProblem: null,
    questionNum: 0,
    totalQuestions: 10,
    correct: 0,
    wrong: 0,
    streak: 0,
    bestStreak: 0,
    totalCorrect: 0,
    totalWrong: 0,
    xp: 0,
    level: 1,
    hintUsed: false,
    stats: { suma: { correct: 0, total: 0 }, resta: { correct: 0, total: 0 }, multiplicacion: { correct: 0, total: 0 }, division: { correct: 0, total: 0 } }
};

function enterApp() {
    SoundFX.play('start');
    const splash = document.getElementById('splash');
    splash.classList.add('hidden');
    setTimeout(() => {
        document.getElementById('app').classList.remove('hidden');
        createParticles();
        updateDashboard();
    }, 600);
}

function createParticles() {
    const bg = document.getElementById('particles-bg');
    const colors = ['#6C63FF', '#FF6B6B', '#FFD93D', '#00C9A7', '#8B5CF6'];
    const symbols = ['+', '-', 'x', '/', '=', '1', '2', '3', '4', '5'];
    for (let i = 0; i < 30; i++) {
        const p = document.createElement('div');
        p.className = 'particle';
        const size = Math.random() * 20 + 8;
        p.style.width = size + 'px';
        p.style.height = size + 'px';
        p.style.left = Math.random() * 100 + '%';
        p.style.background = colors[Math.floor(Math.random() * colors.length)];
        p.style.animationDuration = (Math.random() * 15 + 10) + 's';
        p.style.animationDelay = (Math.random() * 10) + 's';
        if (Math.random() > 0.5) {
            p.textContent = symbols[Math.floor(Math.random() * symbols.length)];
            p.style.display = 'flex';
            p.style.alignItems = 'center';
            p.style.justifyContent = 'center';
            p.style.fontSize = (size * 0.6) + 'px';
            p.style.fontWeight = '900';
            p.style.color = 'white';
            p.style.background = 'transparent';
        }
        bg.appendChild(p);
    }
}

function updateDashboard() {
    const total = state.totalCorrect + state.totalWrong;
    document.getElementById('statCorrect').textContent = state.totalCorrect;
    document.getElementById('statWrong').textContent = state.totalWrong;
    document.getElementById('statAccuracy').textContent = total > 0 ? Math.round((state.totalCorrect / total) * 100) + '%' : '0%';
    document.getElementById('statBestStreak').textContent = state.bestStreak;
    document.getElementById('totalXP').textContent = state.xp;
    document.getElementById('currentLevel').textContent = state.level;
    document.getElementById('streakCount').textContent = state.streak;

    Object.keys(state.stats).forEach(op => {
        const s = state.stats[op];
        const pct = s.total > 0 ? Math.round((s.correct / s.total) * 100) : 0;
        const capOp = op.charAt(0).toUpperCase() + op.slice(1);
        document.getElementById('prog' + capOp).style.width = pct + '%';
        document.getElementById('prog' + capOp + 'Text').textContent = pct + '%';
    });
}

function selectOperation(op) {
    SoundFX.play('click');
    state.operation = op;
    document.getElementById('difficultyTitle').style.display = 'block';
    document.getElementById('difficultySelector').style.display = 'grid';
    document.getElementById('difficultySelector').scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function selectDifficulty(diff) {
    SoundFX.play('click');
    state.difficulty = diff;
    startGame();
}

function startGame() {
    SoundFX.play('start');
    state.questionNum = 0;
    state.correct = 0;
    state.wrong = 0;
    state.streak = 0;

    const diffNames = { 1: 'Facil', 2: 'Normal', 3: 'Avanzado' };
    const opNames = { suma: 'Sumar', resta: 'Restar', multiplicacion: 'Multiplicar', division: 'Dividir' };
    const opSymbols = { suma: '+', resta: '-', multiplicacion: 'x', division: '/' };
    const opColors = { suma: '#6C63FF', resta: '#FF6B6B', multiplicacion: '#FFD93D', division: '#00C9A7' };

    document.getElementById('gameOpBadge').textContent = opSymbols[state.operation];
    document.getElementById('gameOpBadge').style.background = opColors[state.operation];
    document.getElementById('gameOpName').textContent = opNames[state.operation];
    document.getElementById('gameDiffBadge').textContent = diffNames[state.difficulty];
    document.getElementById('gameTotalQuestions').textContent = state.totalQuestions;

    document.getElementById('dashboard').classList.add('hidden');
    document.getElementById('gameScreen').classList.remove('hidden');
    document.getElementById('resultsOverlay').classList.add('hidden');

    loadProblem();
}

async function loadProblem() {
    state.hintUsed = false;
    document.getElementById('hintSection').style.display = 'none';

    try {
        const res = await fetch('/api/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ operation: state.operation, difficulty: state.difficulty })
        });
        const data = await res.json();
        state.currentProblem = data;
        state.questionNum++;

        document.getElementById('gameQuestionNum').textContent = state.questionNum;
        document.getElementById('numA').textContent = data.a;
        document.getElementById('numB').textContent = data.b;
        document.getElementById('opSymbol').textContent = data.symbol;
        document.getElementById('answerInput').value = '';
        document.getElementById('answerInput').focus();

        const pct = ((state.questionNum - 1) / state.totalQuestions) * 100;
        document.getElementById('gameProgressBar').style.width = pct + '%';

        generateVisualHint(data);
    } catch (e) {
        generateLocalProblem();
    }
}

function generateLocalProblem() {
    const op = state.operation;
    const diff = state.difficulty;
    let a, b, answer, symbol;

    if (diff === 1) { a = randInt(1, 10); b = randInt(1, 10); }
    else if (diff === 2) { a = randInt(10, 50); b = randInt(10, 50); }
    else { a = randInt(50, 200); b = randInt(50, 200); }

    if (op === 'suma') { answer = a + b; symbol = '+'; }
    else if (op === 'resta') {
        if (a < b) [a, b] = [b, a];
        answer = a - b; symbol = '-';
    } else if (op === 'multiplicacion') {
        a = randInt(2, 12); b = randInt(2, 12);
        answer = a * b; symbol = 'x';
    } else {
        b = randInt(1, 12); answer = randInt(1, 12);
        a = b * answer; symbol = '/';
    }

    state.currentProblem = { a, b, operation: op, symbol, answer, difficulty: diff };
    state.questionNum++;

    document.getElementById('gameQuestionNum').textContent = state.questionNum;
    document.getElementById('numA').textContent = a;
    document.getElementById('numB').textContent = b;
    document.getElementById('opSymbol').textContent = symbol;
    document.getElementById('answerInput').value = '';
    document.getElementById('answerInput').focus();

    document.getElementById('gameProgressBar').style.width = (((state.questionNum - 1) / state.totalQuestions) * 100) + '%';

    generateVisualHint(state.currentProblem);
}

function randInt(min, max) { return Math.floor(Math.random() * (max - min + 1)) + min; }

function generateVisualHint(problem) {
    const visual = document.getElementById('problemVisual');
    const op = problem.operation;

    if (op === 'suma' && problem.difficulty <= 2) {
        let html = '';
        for (let i = 0; i < problem.a; i++) html += '<span class="vis-item">🟦</span>';
        html += '<span style="margin:0 8px;font-size:1.5rem;color:#FFD93D">+</span>';
        for (let i = 0; i < problem.b; i++) html += '<span class="vis-item">🟥</span>';
        visual.innerHTML = html;
    } else if (op === 'resta' && problem.difficulty <= 2) {
        let html = '';
        for (let i = 0; i < problem.a; i++) html += '<span class="vis-item">🟦</span>';
        html += '<br><span style="font-size:1rem;color:#FF6B6B">Quita ' + problem.b + '</span>';
        visual.innerHTML = html;
    } else if (op === 'multiplicacion' && problem.difficulty <= 1) {
        let html = '';
        for (let r = 0; r < problem.b; r++) {
            for (let c = 0; c < problem.a; c++) html += '<span class="vis-item">🟩</span>';
            html += '<br>';
        }
        visual.innerHTML = html;
    } else {
        visual.innerHTML = '<span style="font-size:2rem">' + getEmojiForOp(op) + '</span>';
    }
}

function getEmojiForOp(op) {
    const emojis = { suma: '➕', resta: '➖', multiplicacion: '✖️', division: '➗' };
    return emojis[op] || '🔢';
}

async function submitAnswer() {
    const input = document.getElementById('answerInput');
    const userAnswer = input.value.trim();
    if (userAnswer === '') return;

    SoundFX.play('click');

    try {
        const res = await fetch('/api/check', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_answer: userAnswer, correct_answer: state.currentProblem.answer })
        });
        const data = await res.json();
        handleAnswer(data.correct, parseInt(userAnswer));
    } catch {
        const correct = parseInt(userAnswer) === state.currentProblem.answer;
        handleAnswer(correct, parseInt(userAnswer));
    }
}

function handleAnswer(isCorrect) {
    const card = document.getElementById('problemCard');

    if (isCorrect) {
        SoundFX.play('correct');
        state.correct++;
        state.totalCorrect++;
        state.streak++;
        if (state.streak > state.bestStreak) state.bestStreak = state.streak;
        state.stats[state.operation].correct++;
        state.stats[state.operation].total++;

        let xpGain = 10;
        if (state.difficulty === 2) xpGain = 15;
        if (state.difficulty === 3) xpGain = 25;
        if (state.streak >= 5) xpGain += 5;
        if (state.hintUsed) xpGain = Math.floor(xpGain / 2);
        state.xp += xpGain;

        if (state.streak % 5 === 0 && state.streak > 0) {
            SoundFX.play('streak');
        }

        const newLevel = Math.floor(state.xp / 100) + 1;
        if (newLevel > state.level) {
            state.level = newLevel;
            SoundFX.play('levelup');
            showFeedback(true, xpGain, 'levelup');
        } else {
            showFeedback(true, xpGain);
        }

        createConfetti();
    } else {
        SoundFX.play('wrong');
        card.classList.add('shake');
        setTimeout(() => card.classList.remove('shake'), 400);
        state.wrong++;
        state.totalWrong++;
        state.streak = 0;
        state.stats[state.operation].total++;
        showFeedback(false, 0);
    }

    updateDashboard();
}

function showFeedback(correct, xp, type) {
    const overlay = document.getElementById('feedbackOverlay');
    const icon = document.getElementById('feedbackIcon');
    const title = document.getElementById('feedbackTitle');
    const msg = document.getElementById('feedbackMessage');
    const xpEl = document.getElementById('feedbackXP');
    const btn = document.getElementById('btnNext');

    overlay.classList.remove('hidden');

    if (correct) {
        const msgs = [
            ['Excelente!', 'Respuesta correcta, sigue asi!'],
            ['Genial!', 'Muy bien, eres un genio!'],
            ['Perfecto!', 'No te detengas!'],
            ['Fantastico!', 'Lo estas haciendo increible!'],
            ['Brillante!', 'Eres una estrella de las matematicas!']
        ];
        const [t, m] = msgs[Math.floor(Math.random() * msgs.length)];
        title.textContent = t;
        msg.textContent = m;
        icon.textContent = type === 'levelup' ? '🎊' : '🎉';
        xpEl.textContent = '+' + xp + ' XP';
        xpEl.style.display = 'block';
    } else {
        title.textContent = 'Intenta de nuevo!';
        msg.textContent = 'La respuesta correcta era: ' + state.currentProblem.answer;
        icon.textContent = '💪';
        xpEl.style.display = 'none';
    }

    if (state.questionNum >= state.totalQuestions) {
        btn.textContent = 'Ver Resultados 🏆';
        btn.onclick = showResults;
    } else {
        btn.textContent = 'Siguiente ➡';
        btn.onclick = nextProblem;
    }
}

function nextProblem() {
    SoundFX.play('click');
    document.getElementById('feedbackOverlay').classList.add('hidden');
    loadProblem();
}

function showHint() {
    SoundFX.play('hint');
    const p = state.currentProblem;
    const hint = document.getElementById('hintBox');
    const section = document.getElementById('hintSection');

    let hintText = '';
    if (p.operation === 'suma') {
        hintText = 'Puedes contar: ' + p.a + ' + ' + p.b + ' = empieza en ' + p.a + ' y cuenta ' + p.b + ' mas';
    } else if (p.operation === 'resta') {
        hintText = 'Empieza en ' + p.a + ' y quita ' + p.b + '. Piensa: ' + p.a + ' - ' + p.b + ' = ?';
    } else if (p.operation === 'multiplicacion') {
        hintText = p.a + ' x ' + p.b + ' es como sumar ' + p.a + ', ' + p.b + ' veces. ' + p.a + ' + ' + p.a + '...';
    } else {
        hintText = 'Piensalo al reves: ' + p.b + ' x ? = ' + p.a + '. Que numero multiplicado por ' + p.b + ' da ' + p.a + '?';
    }

    hint.textContent = hintText;
    section.style.display = 'block';
    state.hintUsed = true;
    document.getElementById('btnHint').style.display = 'none';
}

function showResults() {
    SoundFX.play('finish');
    document.getElementById('feedbackOverlay').classList.add('hidden');
    const overlay = document.getElementById('resultsOverlay');
    overlay.classList.remove('hidden');

    document.getElementById('resultsScore').textContent = state.correct + '/' + state.totalQuestions;

    const pct = Math.round((state.correct / state.totalQuestions) * 100);
    let msg, stars;

    if (pct >= 90) { msg = 'Eres un genio de las matematicas!'; stars = '⭐⭐⭐'; }
    else if (pct >= 70) { msg = 'Muy buen trabajo, sigue practicando!'; stars = '⭐⭐'; }
    else if (pct >= 50) { msg = 'Buen intento, practica mas!'; stars = '⭐'; }
    else { msg = 'No te rindas, la practica hace al maestro!'; stars = '💪'; }

    document.getElementById('resultsMessage').textContent = msg;
    document.getElementById('resultsXP').textContent = '+' + (state.correct * 10) + ' XP ganados';
    document.getElementById('resultsStars').textContent = stars;

    createConfetti();
}

function playAgain() {
    SoundFX.play('click');
    document.getElementById('resultsOverlay').classList.add('hidden');
    startGame();
}

function backToDashboard() {
    SoundFX.play('click');
    document.getElementById('resultsOverlay').classList.add('hidden');
    document.getElementById('feedbackOverlay').classList.add('hidden');
    document.getElementById('gameScreen').classList.add('hidden');
    document.getElementById('dashboard').classList.remove('hidden');
    document.getElementById('difficultyTitle').style.display = 'none';
    document.getElementById('difficultySelector').style.display = 'none';
    document.getElementById('btnHint').style.display = 'block';
    updateDashboard();
}

function createConfetti() {
    const colors = ['#6C63FF', '#FF6B6B', '#FFD93D', '#00C9A7', '#8B5CF6', '#FF8C42'];
    for (let i = 0; i < 40; i++) {
        const piece = document.createElement('div');
        piece.className = 'confetti-piece';
        piece.style.left = Math.random() * 100 + 'vw';
        piece.style.top = Math.random() * 50 + 50 + 'vh';
        piece.style.background = colors[Math.floor(Math.random() * colors.length)];
        piece.style.animationDuration = (Math.random() * 1 + 0.5) + 's';
        piece.style.animationDelay = (Math.random() * 0.5) + 's';
        piece.style.width = (Math.random() * 8 + 5) + 'px';
        piece.style.height = (Math.random() * 8 + 5) + 'px';
        piece.style.borderRadius = Math.random() > 0.5 ? '50%' : '2px';
        document.body.appendChild(piece);
        setTimeout(() => piece.remove(), 2000);
    }
}
