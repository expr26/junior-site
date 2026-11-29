/* Year 4 times tables check practice (/times-tables-check/).
   25 questions from the 2 to 12 times tables, typed on a number pad (or the keyboard).
   Default: no timer, right/wrong shown after each answer, the fact shown when wrong.
   Parent setting "js-mtc" = {timed: true}: 6 seconds a question, 3 seconds between, no feedback until the end (like the real check).
   Saved in js-game-v1 under S.mtc = { runs, best, last: {at, score}, missed: { "7x8": n } }. Stars come from game.js. */
(function () {
  var box = document.getElementById('mtc');
  if (!box || !window.JG) return;
  var SET = 'js-mtc', N = 25, TIME = 6, PAUSE = 3;
  var mascotSvg = box.querySelector('.mascot').outerHTML;
  var sw = document.getElementById('mtc-timed');
  function getSet() { try { return JSON.parse(localStorage.getItem(SET)) || {}; } catch (e) { return {}; } }
  function putSet(o) { try { localStorage.setItem(SET, JSON.stringify(o)); } catch (e) {} }
  var timed = !!getSet().timed;
  if (sw) {
    sw.checked = timed;
    if (timed) document.getElementById('mtc-parent').open = true;
    sw.addEventListener('change', function () { timed = sw.checked; putSet({ timed: timed }); intro(); });
  }
  function h(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }

  /* 25 different facts. The 6, 7, 8, 9 and 12 times tables come up more often, as they are the hardest. */
  function makeQs() {
    var pool = [], seen = {};
    for (var a = 2; a <= 12; a++) for (var b = 2; b <= 12; b++) {
      var w = ([6, 7, 8, 9, 12].indexOf(a) >= 0 ? 2 : 1) + ([6, 7, 8, 9, 12].indexOf(b) >= 0 ? 1 : 0);
      for (var k = 0; k < w; k++) pool.push([a, b]);
    }
    var out = [];
    while (out.length < N) {
      var p = pool[Math.floor(Math.random() * pool.length)], key = Math.min(p[0], p[1]) + 'x' + Math.max(p[0], p[1]);
      if (seen[key]) continue;
      seen[key] = 1; out.push(p);
    }
    return out;
  }

  var Q, i, res, earned, timer, combo;
  function stop() { if (timer) { clearInterval(timer); clearTimeout(timer); timer = null; } }

  function intro() {
    stop();
    box.innerHTML = '';
    var m = h('div', 'runner-mascot', mascotSvg + '<p class="bubble">' + (timed
      ? '25 questions with <b>real check timing</b>: 6 seconds each. You\'ll see your score at the end. Ready?'
      : '25 times tables questions. No rush! Type the answer and press ✔.') + '</p>');
    var go = h('button', 'btn', timed ? 'Start the timed check' : 'Start'); go.type = 'button';
    go.addEventListener('click', start);
    m.appendChild(go); box.appendChild(m);
  }

  function start() { Q = makeQs(); i = 0; res = []; earned = 0; combo = 0; timed ? pause() : show(); }

  function head() {
    var bar = h('div', 'r-head');
    var dots = h('ol', 'r-dots'); dots.setAttribute('aria-label', 'Question ' + (i + 1) + ' of ' + N);
    for (var k = 0; k < N; k++) dots.appendChild(h('li', k < i ? (timed ? 'done' : res[k].ok ? 'good' : 'missed') : k === i ? 'now' : ''));
    bar.appendChild(dots);
    if (!timed) bar.appendChild(h('span', 'r-points', '⭐ +' + earned));
    return bar;
  }

  function pause() {   /* timed mode: 3 seconds between questions, like the real check */
    box.innerHTML = '';
    box.appendChild(head());
    box.appendChild(h('div', 'qcard mtc-card mtc-wait', '<p class="mtc-q">Get ready…</p><p class="small">Question ' + (i + 1) + ' of ' + N + '</p>'));
    timer = setTimeout(show, PAUSE * 1000);
  }

  function show() {
    stop();
    var q = Q[i], val = '', locked = false;
    box.innerHTML = '';
    box.appendChild(head());
    var card = h('div', 'qcard mtc-card');
    card.appendChild(h('p', 'q-num', 'Question ' + (i + 1) + ' of ' + N));
    var line = h('p', 'mtc-q', q[0] + ' × ' + q[1] + ' = <span class="mtc-ans" aria-live="off"></span>');
    line.setAttribute('aria-label', q[0] + ' times ' + q[1]);
    card.appendChild(line);
    var ans = line.querySelector('.mtc-ans');
    if (timed) { var tb = h('div', 'mtc-time', '<i></i>'); card.appendChild(tb); }
    var pad = h('div', 'mtc-pad');
    ['1', '2', '3', '4', '5', '6', '7', '8', '9', '⌫', '0', '✔'].forEach(function (k) {
      var b = h('button', 'mtc-key' + (k === '✔' ? ' ok' : k === '⌫' ? ' del' : ''), k); b.type = 'button';
      b.setAttribute('aria-label', k === '✔' ? 'Enter' : k === '⌫' ? 'Delete' : k);
      b.addEventListener('click', function () { key(k); });
      pad.appendChild(b);
    });
    card.appendChild(pad);
    var fb = h('div', 'q-feedback'); fb.setAttribute('role', 'status'); card.appendChild(fb);
    box.appendChild(card);
    if (i > 0) box.scrollIntoView({ block: 'start', behavior: 'smooth' });

    function key(k) {
      if (locked) return;
      if (k === '⌫') val = val.slice(0, -1);
      else if (k === '✔') { if (val) submit(); return; }
      else if (val.length < 3) val += k;
      ans.textContent = val;
    }
    function onKey(e) {
      if (!document.body.contains(card)) { document.removeEventListener('keydown', onKey); return; }
      if (/^[0-9]$/.test(e.key)) key(e.key);
      else if (e.key === 'Backspace') { e.preventDefault(); key('⌫'); }
      else if (e.key === 'Enter') { e.preventDefault(); key('✔'); }
    }
    document.addEventListener('keydown', onKey);

    if (timed) {
      var left = TIME * 10, fill = tb.querySelector('i');
      timer = setInterval(function () {
        left--; fill.style.width = (100 * left / (TIME * 10)) + '%';
        if (left <= 0) submit(true);
      }, 100);
    }

    function submit(outOfTime) {
      if (locked) return;
      locked = true; stop();
      document.removeEventListener('keydown', onKey);
      var ok = !outOfTime && +val === q[0] * q[1];
      res[i] = { a: q[0], b: q[1], got: val, ok: ok };
      combo = ok ? combo + 1 : 0;
      earned += JG.answer(ok ? 'first' : 'missed', combo, false, 'maths');
      if (timed) { i++; return i < N ? pause() : finish(); }
      pad.querySelectorAll('button').forEach(function (b) { b.disabled = true; });
      ans.classList.add(ok ? 'right' : 'wrong');
      if (ok) {
        card.classList.add('pop');
        fb.className = 'q-feedback good'; fb.innerHTML = '<p class="fb-title">✅ Yes!</p>';
      } else {
        card.classList.add('shake');
        fb.className = 'q-feedback missed';
        fb.innerHTML = '<p class="fb-title">Not quite. ' + q[0] + ' × ' + q[1] + ' = <b>' + q[0] * q[1] + '</b></p><p class="small">Say it out loud once: it helps it stick.</p>';
      }
      var nx = h('button', 'btn next', i + 1 < N ? 'Next →' : 'See my score 🎉'); nx.type = 'button';
      nx.addEventListener('click', function () { i++; i < N ? show() : finish(); });
      fb.appendChild(nx); nx.focus({ preventScroll: true });
      var hd = box.querySelector('.r-head'); if (hd) box.replaceChild(head(), hd);
    }
  }

  function finish() {
    stop();
    var score = res.filter(function (r) { return r.ok; }).length;
    var S = JG.state();
    S.mtc = S.mtc || { runs: 0, best: 0, missed: {} };
    S.mtc.runs++; S.mtc.best = Math.max(S.mtc.best, score); S.mtc.last = { at: JG.today(), score: score, timed: timed };
    res.forEach(function (r) { if (!r.ok) { var k = r.a + 'x' + r.b; S.mtc.missed[k] = (S.mtc.missed[k] || 0) + 1; } });
    JG.award('mtc');
    if (score === N) JG.award('mtc-25');
    JG.save();
    var badges = JG.drain();
    var miss = res.filter(function (r) { return !r.ok; });
    var tables = {}; miss.forEach(function (r) { tables[r.a] = 1; tables[r.b] = 1; });
    box.innerHTML = '';
    var end = h('div', 'endcard');
    end.innerHTML = '<div class="end-mascot cheer">' + mascotSvg + '</div>' +
      '<h3>' + score + ' out of ' + N + '</h3>' +
      '<p>' + (score === N ? 'Every single one! Your times tables are super strong.' :
        score >= 20 ? 'Brilliant work! Just a few facts to practise.' :
        score >= 12 ? 'Good effort! Practise the facts below and try again: you\'ll see your score grow.' :
        'Well done for finishing! Times tables take practice. Start with one table at a time below.') + '</p>' +
      (miss.length ? '<h4>Facts to practise</h4><ul class="mtc-miss">' + miss.map(function (r) {
        return '<li>' + r.a + ' × ' + r.b + ' = <b>' + r.a * r.b + '</b>' + (r.got ? ' <span class="small">(you typed ' + r.got + ')</span>' : timed ? ' <span class="small">(no answer)</span>' : '') + '</li>';
      }).join('') + '</ul><p class="small">Printable sheets: ' + Object.keys(tables).sort(function (a, b) { return a - b; }).map(function (t) {
        return '<a href="/printables/' + t + '-times-table/">' + t + ' times table</a>';
      }).join(' · ') + '</p>' : '') +
      '<p class="end-score"><b>+' + earned + ' ⭐</b> for finishing</p>' +
      (S.mtc.runs > 1 ? '<p class="small">Your best score on this device: ' + S.mtc.best + ' out of ' + N + '.</p>' : '') +
      (badges.length ? '<div class="end-badges"><p><b>New badges</b></p>' + badges.map(function (b) { return '<span class="badge-pill"><span>' + b.icon + '</span>' + b.name + '</span>'; }).join('') + '</div>' : '') +
      '<p class="actions"><button class="btn" type="button" id="again">Try 25 new questions</button><a class="btn ghost" href="/games/times-table-trainer/">Times Table Trainer</a></p>';
    box.appendChild(end);
    end.querySelector('#again').addEventListener('click', start);
    if (score >= 20) JG.confetti(120);
    end.scrollIntoView({ block: 'start', behavior: 'smooth' });
  }

  intro();
})();
