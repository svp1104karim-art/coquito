const SoundFX = {
    ctx: null,

    init() {
        if (!this.ctx) {
            this.ctx = new (window.AudioContext || window.webkitAudioContext)();
        }
    },

    play(type) {
        this.init();
        const ctx = this.ctx;
        const now = ctx.currentTime;

        switch (type) {
            case 'correct': this._playCorrect(ctx, now); break;
            case 'wrong': this._playWrong(ctx, now); break;
            case 'click': this._playClick(ctx, now); break;
            case 'levelup': this._playLevelUp(ctx, now); break;
            case 'streak': this._playStreak(ctx, now); break;
            case 'finish': this._playFinish(ctx, now); break;
            case 'hint': this._playHint(ctx, now); break;
            case 'start': this._playStart(ctx, now); break;
        }
    },

    _osc(ctx, freq, start, dur, type = 'sine', gain = 0.3) {
        const o = ctx.createOscillator();
        const g = ctx.createGain();
        o.type = type;
        o.frequency.value = freq;
        g.gain.setValueAtTime(gain, start);
        g.gain.exponentialRampToValueAtTime(0.001, start + dur);
        o.connect(g);
        g.connect(ctx.destination);
        o.start(start);
        o.stop(start + dur);
    },

    _playCorrect(ctx, now) {
        this._osc(ctx, 523, now, 0.15, 'sine', 0.25);
        this._osc(ctx, 659, now + 0.1, 0.15, 'sine', 0.25);
        this._osc(ctx, 784, now + 0.2, 0.3, 'sine', 0.3);
    },

    _playWrong(ctx, now) {
        this._osc(ctx, 300, now, 0.2, 'sawtooth', 0.15);
        this._osc(ctx, 250, now + 0.15, 0.3, 'sawtooth', 0.15);
    },

    _playClick(ctx, now) {
        this._osc(ctx, 800, now, 0.05, 'sine', 0.15);
    },

    _playLevelUp(ctx, now) {
        [523, 587, 659, 698, 784, 880, 988, 1047].forEach((f, i) => {
            this._osc(ctx, f, now + i * 0.08, 0.2, 'sine', 0.2);
        });
    },

    _playStreak(ctx, now) {
        this._osc(ctx, 660, now, 0.1, 'sine', 0.2);
        this._osc(ctx, 880, now + 0.1, 0.1, 'sine', 0.2);
        this._osc(ctx, 1100, now + 0.2, 0.25, 'sine', 0.25);
    },

    _playFinish(ctx, now) {
        const notes = [523, 659, 784, 1047, 784, 1047, 1319];
        notes.forEach((f, i) => {
            this._osc(ctx, f, now + i * 0.12, 0.25, 'sine', 0.2);
        });
    },

    _playHint(ctx, now) {
        this._osc(ctx, 440, now, 0.1, 'triangle', 0.2);
        this._osc(ctx, 550, now + 0.1, 0.15, 'triangle', 0.2);
    },

    _playStart(ctx, now) {
        this._osc(ctx, 400, now, 0.15, 'sine', 0.2);
        this._osc(ctx, 600, now + 0.15, 0.15, 'sine', 0.2);
        this._osc(ctx, 800, now + 0.3, 0.25, 'sine', 0.25);
    }
};
