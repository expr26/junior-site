/* Problem of the week (/problem-of-the-week/).
   Hub: picks this week's two problems from #potw-data by date (week 1 starts on data.start, a Monday;
   after the last week it starts again) and hides later problems from the archive.
   Problem page: checks the typed answer against data-a, as many tries as the child likes, no timer.
   Saved in js-game-v1 under S.potw = { slug: 'first' | 'later' }. Stars and badges come from game.js. */
(function () {
  var data = document.getElementById('potw-data');
  if (data) {
    var D = JSON.parse(data.textContent);
    var start = new Date(D.start + 'T00:00:00'), now = new Date();
    var w = Math.floor((now - start) / (7 * 864e5));
    var real = Math.max(0, w), week = (real % D.n) + 1;
    var box = document.getElementById('potw-week');
    var html = '';
    ['junior', 'senior'].forEach(function (lv) {
      var p = D.p[week + '-' + lv], old = box.querySelector('[data-level="' + lv + '"]');
      if (!p || !old) return;
      old.href = p[1]; old.setAttribute('data-week', week);
      old.querySelector('h3').textContent = p[0];
      old.querySelector('p').textContent = 'Week ' + week;
    });
    var S = window.JG && JG.state();
    box.querySelectorAll('a').forEach(function (a) {
      var slug = a.getAttribute('href').split('/')[2];
      if (S && S.potw && S.potw[slug]) a.querySelector('.go').textContent = '✅ Solved! Read the solution →';
    });
    /* archive: before the list runs out, hide this week's and future problems; after that, show them all */
    if (real < D.n) document.querySelectorAll('#potw-archive li').forEach(function (li) {
      if (+li.getAttribute('data-week') >= week) li.hidden = true;
    });
    var arch = document.getElementById('potw-archive');
    if (arch && !arch.querySelector('li:not([hidden])')) arch.innerHTML = '<li>The first problems are above. Come back next Monday for a new one!</li>';
    return;
  }

  var card = document.getElementById('potw');
  if (!card) return;
  var slug = card.getAttribute('data-slug'), ok = JSON.parse(card.getAttribute('data-a'));
  var form = card.querySelector('form'), inp = document.getElementById('potw-in'), fb = document.getElementById('potw-fb');
  var tries = 0, hinted = false, done = false;
  card.querySelector('.potw-hint').addEventListener('toggle', function () { hinted = true; });
  var unit = (card.getAttribute('data-u') || '').toLowerCase().replace(/\s/g, '');
  function norm(s) {
    s = String(s).toLowerCase().replace(/\s/g, '');
    if (unit && unit !== '£' && s.slice(-unit.length) === unit) s = s.slice(0, -unit.length);
    return s.replace(/[£,°]|cm²|cm2|cm|km\/h|kmh|sheep|ways|years?|days?|p$/g, '').replace(/\.0+$/, '');
  }
  var S0 = window.JG && JG.state();
  if (S0 && S0.potw && S0.potw[slug]) { fb.hidden = false; fb.className = 'q-feedback good'; fb.textContent = '✅ You have already solved this one. Well done!'; }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = norm(inp.value);
    if (!v || done) return;
    tries++;
    var right = ok.some(function (a) { return norm(a) === v; });
    fb.hidden = false;
    if (right) {
      done = true;
      fb.className = 'q-feedback good';
      fb.innerHTML = '🎉 <b>Yes, that\'s right!</b> ' + (tries > 1 ? 'You kept going and cracked it. ' : '') + 'Now read the solution to see one way to think about it.';
      document.getElementById('potw-sol').open = true;
      if (window.JG) {
        var S = JG.state(); S.potw = S.potw || {};
        var fresh = !S.potw[slug];
        if (fresh) {
          JG.answer(tries === 1 ? 'first' : 'second', 1, hinted, 'maths');
          S.potw[slug] = tries === 1 ? 'first' : 'later';
          var n = Object.keys(S.potw).length;
          JG.award('potw');
          if (n >= 5) JG.award('potw-5');
          JG.save();
        }
        JG.confetti(120);
      }
    } else {
      fb.className = 'q-feedback hint';
      fb.innerHTML = tries === 1 ? 'Not quite yet. Have another go! Check your working, or open the hint.'
        : 'Still not there. That\'s fine: tricky problems take a few tries. Try the hint, or read the solution and learn the idea.';
    }
  });
})();
