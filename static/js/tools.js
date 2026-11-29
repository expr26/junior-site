/* Free maths tools (/tools/<slug>/): protractor, fraction wall, number line, multiplication grid, unit converter.
   One file; the tool is picked by data-tool on #tool. Nothing is saved or sent. No timers. */
(function () {
  var box = document.getElementById('tool');
  if (!box) return;
  var NS = 'http://www.w3.org/2000/svg';
  function h(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function s(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function pt(svg, ev) {   // pointer position in SVG units
    var r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
    return { x: (ev.clientX - r.left) * vb.width / r.width + vb.x, y: (ev.clientY - r.top) * vb.height / r.height + vb.y };
  }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
  function frac(n, d) { return '<span class="fr"><span>' + n + '</span><span>' + d + '</span></span>'; }

  /* ---------- protractor ---------- */
  function protractor() {
    var CX = 200, CY = 205, R = 180, ang = 50, target = null;
    var svg = s('svg', { viewBox: '0 0 400 230', class: 'tl-svg', role: 'img', 'aria-label': 'Protractor' });
    s('path', { d: 'M' + (CX - R) + ' ' + CY + ' A' + R + ' ' + R + ' 0 0 1 ' + (CX + R) + ' ' + CY + ' Z', class: 'tl-pro' }, svg);
    for (var a = 0; a <= 180; a++) {
      var len = a % 10 === 0 ? 16 : a % 5 === 0 ? 11 : 6, c = Math.cos(a * Math.PI / 180), sn = Math.sin(a * Math.PI / 180);
      s('line', { x1: CX + R * c, y1: CY - R * sn, x2: CX + (R - len) * c, y2: CY - (R - len) * sn, class: 'tl-tick' }, svg);
      if (a % 10 === 0) {
        s('text', { x: CX + (R - 28) * c, y: CY - (R - 28) * sn + (a % 180 ? 4 : -6), class: 'tl-num' }, svg).textContent = a;
        s('text', { x: CX + (R - 50) * c, y: CY - (R - 52) * sn + (a % 180 ? 4 : -6), class: 'tl-num in' }, svg).textContent = 180 - a;
      }
    }
    s('line', { x1: CX - R, y1: CY, x2: CX + R, y2: CY, class: 'tl-base' }, svg);
    var tgt = s('line', { x1: CX, y1: CY, x2: CX, y2: CY, class: 'tl-target' }, svg);
    var arc = s('path', { class: 'tl-arc' }, svg);
    var arm = s('line', { x1: CX, y1: CY, class: 'tl-arm' }, svg);
    var knob = s('circle', { r: 12, class: 'tl-knob' }, svg);
    s('circle', { cx: CX, cy: CY, r: 5, class: 'tl-centre' }, svg);
    var out = h('p', 'tl-out'), range = h('input'), lab = h('label', 'tl-range', 'Angle ');
    range.type = 'range'; range.min = 0; range.max = 180; range.value = ang; range.setAttribute('aria-label', 'Angle in degrees');
    lab.appendChild(range);
    var prac = h('div', 'tl-prac');
    function kind(a) { return a === 0 ? 'no turn at all' : a < 90 ? 'acute' : a === 90 ? 'a right angle' : a < 180 ? 'obtuse' : 'a straight line'; }
    function draw() {
      var c = Math.cos(ang * Math.PI / 180), sn = Math.sin(ang * Math.PI / 180), r = 60;
      arm.setAttribute('x2', CX + (R + 8) * c); arm.setAttribute('y2', CY - (R + 8) * sn);
      knob.setAttribute('cx', CX + (R - 70) * c); knob.setAttribute('cy', CY - (R - 70) * sn);
      arc.setAttribute('d', ang ? 'M' + (CX + r) + ' ' + CY + ' A' + r + ' ' + r + ' 0 0 0 ' + (CX + r * c) + ' ' + (CY - r * sn) : '');
      range.value = ang;
      if (target === null) out.innerHTML = '<b>' + ang + '°</b>: ' + (ang === 0 || ang >= 90 && ang % 90 === 0 ? 'this is ' : 'this angle is ') + kind(ang) + '. Read it on the outer scale, starting from the 0 on the right.';
    }
    function setFrom(ev) {
      var p = pt(svg, ev), a = Math.round(Math.atan2(CY - p.y, p.x - CX) * 180 / Math.PI);
      if (a < 0) a = p.x < CX ? 180 : 0;
      ang = Math.max(0, Math.min(180, a)); draw();
    }
    var drag = false;
    svg.addEventListener('pointerdown', function (e) { if (target !== null) return; drag = true; svg.setPointerCapture(e.pointerId); setFrom(e); });
    svg.addEventListener('pointermove', function (e) { if (drag) setFrom(e); });
    svg.addEventListener('pointerup', function () { drag = false; });
    range.addEventListener('input', function () { if (target === null) { ang = +range.value; draw(); } });

    var start = h('button', 'btn ghost', '🎯 Practise reading angles'); start.type = 'button';
    prac.appendChild(start);
    start.addEventListener('click', newQ);
    function newQ() {
      target = 5 + Math.floor(Math.random() * 35) * 5;   // 5° to 175°, in fives
      if (Math.random() < .4) target += Math.random() < .5 ? 2 : -2;
      var c = Math.cos(target * Math.PI / 180), sn = Math.sin(target * Math.PI / 180);
      tgt.setAttribute('x2', CX + (R + 8) * c); tgt.setAttribute('y2', CY - (R + 8) * sn);
      ang = 0; draw(); arm.style.display = knob.style.display = 'none'; range.disabled = true;
      out.innerHTML = 'What angle does the orange line make with the 0 line on the right? Count up from 0 on the outer scale.';
      prac.innerHTML = '';
      var f = h('form', 'form tl-form'), inp = h('input'), go = h('button', 'btn', 'Check'), fb = h('p', 'q-feedback');
      inp.inputMode = 'numeric'; inp.maxLength = 3; inp.setAttribute('aria-label', 'Angle in degrees'); go.type = 'submit'; fb.hidden = true;
      f.appendChild(inp); f.appendChild(h('span', 'tl-deg', '°')); f.appendChild(go); prac.appendChild(f); prac.appendChild(fb);
      var tries = 0;
      f.addEventListener('submit', function (e) {
        e.preventDefault(); var v = parseInt(inp.value, 10); if (isNaN(v)) return;
        tries++; fb.hidden = false;
        if (Math.abs(v - target) <= 1) {
          fb.className = 'q-feedback good'; fb.innerHTML = '🎉 Yes! It is <b>' + target + '°</b>, ' + kind(target) + '.';
          if (window.JG) JG.answer(tries === 1 ? 'first' : 'second', 1, false, 'maths');
          var nx = h('button', 'btn', 'Next angle →'); nx.type = 'button'; nx.addEventListener('click', newQ); fb.appendChild(document.createTextNode(' ')); fb.appendChild(nx);
          f.querySelector('button').disabled = true;
        } else if (Math.abs(v - (180 - target)) <= 1) {
          fb.className = 'q-feedback hint'; fb.textContent = 'Careful: that is the reading on the inner scale. Start counting from the 0 where the angle starts, on the right.';
        } else {
          fb.className = 'q-feedback hint'; fb.textContent = (target < 90) === (v < 90) ? 'Close the gap: look at the numbers either side of the line and count the small marks (each is 1°).'
            : 'Is the angle smaller or bigger than a right angle (90°)? Check, then try again.';
        }
      });
      var stop = h('button', 'linkish', 'Stop practising'); stop.type = 'button';
      stop.addEventListener('click', function () { target = null; tgt.setAttribute('x2', CX); tgt.setAttribute('y2', CY); arm.style.display = knob.style.display = ''; range.disabled = false; ang = 50; draw(); prac.innerHTML = ''; prac.appendChild(start); });
      prac.appendChild(stop);
      inp.focus();
    }
    box.appendChild(svg); box.appendChild(lab); box.appendChild(out); box.appendChild(prac);
    draw();
  }

  /* ---------- fraction wall ---------- */
  function fractionWall() {
    var ROWS = [1, 2, 3, 4, 5, 6, 8, 10, 12], W = 360, RH = 30, X0 = 30;
    var svg = s('svg', { viewBox: '0 0 ' + (X0 + W + 6) + ' ' + (ROWS.length * (RH + 4) + 6), class: 'tl-svg tl-wall', role: 'img', 'aria-label': 'Fraction wall' });
    var sel = null, line = null;
    var out = h('p', 'tl-out', 'Tap a piece to start.');
    ROWS.forEach(function (n, r) {
      var y = 4 + r * (RH + 4);
      s('text', { x: 2, y: y + RH / 2 + 5, class: 'tl-rowlab' }, svg).textContent = n === 1 ? '1' : '1/' + n;
      for (var k = 0; k < n; k++) {
        var g = s('g', { class: 'tl-piece', 'data-n': n, 'data-k': k + 1, tabindex: 0, role: 'button', 'aria-label': (k + 1) + ' out of ' + n }, svg);
        s('rect', { x: X0 + k * W / n, y: y, width: W / n, height: RH, rx: 4 }, g);
        if (n <= 10) s('text', { x: X0 + (k + .5) * W / n, y: y + RH / 2 + 5, class: 'tl-plab' }, g).textContent = n === 1 ? '1' : '1/' + n;
      }
    });
    line = s('line', { y1: 0, y2: ROWS.length * (RH + 4) + 6, class: 'tl-eqline', style: 'display:none' }, svg);
    function pick(n, k) {
      sel = [n, k];
      svg.querySelectorAll('.tl-piece').forEach(function (g) {
        var gn = +g.getAttribute('data-n'), gk = +g.getAttribute('data-k');
        g.classList.toggle('on', gn === n && gk <= k);
        g.classList.toggle('eq', gn !== n && (gk * n) <= (k * gn) && (k * gn) % n === 0);
      });
      var x = X0 + W * k / n; line.setAttribute('x1', x); line.setAttribute('x2', x); line.style.display = '';
      var eqs = ROWS.filter(function (m) { return (k * m) % n === 0; }).map(function (m) { return m === 1 ? '1' : frac(k * m / n, m); });
      var g0 = gcd(k, n);
      out.innerHTML = 'You shaded ' + (n === 1 ? '<b>1 whole</b>' : frac(k, n)) + '. ' +
        (eqs.length > 1 ? 'Equivalent fractions on this wall: ' + eqs.join(' = ') + '.' : 'No other row lines up exactly with this one on the wall.') +
        (g0 > 1 ? ' In its simplest form it is ' + (k / g0 === n / g0 ? '1' : frac(k / g0, n / g0)) + '.' : '');
    }
    svg.addEventListener('click', function (e) { var g = e.target.closest('.tl-piece'); if (g) pick(+g.getAttribute('data-n'), +g.getAttribute('data-k')); });
    svg.addEventListener('keydown', function (e) { var g = e.target.closest('.tl-piece'); if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); pick(+g.getAttribute('data-n'), +g.getAttribute('data-k')); } });
    box.appendChild(svg); box.appendChild(out);
  }

  /* ---------- number line ---------- */
  function numberLine() {
    /* values are whole numbers of "minor" steps, so decimals never pick up rounding errors */
    var P = [
      { name: '0 to 10', min: 0, n: 10, minor: 1, major: 1, dp: 0 },
      { name: '0 to 20', min: 0, n: 20, minor: 1, major: 5, dp: 0 },
      { name: '0 to 100', min: 0, n: 20, minor: 5, major: 10, dp: 0 },
      { name: '0 to 1000', min: 0, n: 20, minor: 50, major: 100, dp: 0 },
      { name: '0 to 1 (tenths)', min: 0, n: 20, minor: 0.05, major: 0.1, dp: 2 },
      { name: '0 to 1 (hundredths)', min: 0, n: 100, minor: 0.01, major: 0.1, dp: 2 },
      { name: '−10 to 10', min: -10, n: 20, minor: 1, major: 2, dp: 0 }
    ];
    var cur = P[0], pts = [];
    var bar = h('p', 'tl-presets');
    P.forEach(function (p, i) { var b = h('button', 'btn ghost sm', p.name); b.type = 'button'; b.addEventListener('click', function () { cur = p; pts = []; draw(); }); bar.appendChild(b); });
    var X0 = 25, W = 350, Y = 70;
    var svg = s('svg', { viewBox: '0 0 400 120', class: 'tl-svg tl-line', role: 'img', 'aria-label': 'Number line' });
    var out = h('p', 'tl-out');
    function val(i) { return Math.round((cur.min + i * cur.minor) * 100) / 100; }
    function fmt(v) { var t = v.toFixed(cur.dp); if (cur.dp) t = t.replace(/0+$/, '').replace(/\.$/, ''); return (v < 0 ? '−' : '') + t.replace('-', ''); }
    function isMajor(i) { var v = val(i), m = Math.round(v / cur.major * 1000) / 1000; return Math.abs(m - Math.round(m)) < 1e-9; }
    function draw() {
      svg.innerHTML = '';
      s('line', { x1: X0 - 12, y1: Y, x2: X0 + W + 12, y2: Y, class: 'tl-base' }, svg);
      for (var i = 0; i <= cur.n; i++) {
        var x = X0 + W * i / cur.n, mj = isMajor(i);
        s('line', { x1: x, y1: Y - (mj ? 12 : 6), x2: x, y2: Y + (mj ? 12 : 6), class: 'tl-tick' }, svg);
        if (mj && (cur.n <= 20 || i % 10 === 0)) s('text', { x: x, y: Y + 32, class: 'tl-num' }, svg).textContent = fmt(val(i));
      }
      pts.forEach(function (i, k) {
        var x = X0 + W * i / cur.n;
        s('circle', { cx: x, cy: Y, r: 9, class: 'tl-pt p' + k }, svg);
        s('text', { x: x, y: Y - 18, class: 'tl-ptlab' }, svg).textContent = fmt(val(i));
      });
      if (pts.length === 2) {
        var a = X0 + W * pts[0] / cur.n, b = X0 + W * pts[1] / cur.n, mid = (a + b) / 2;
        s('path', { d: 'M' + a + ' ' + (Y - 10) + ' Q' + mid + ' ' + (Y - 70) + ' ' + b + ' ' + (Y - 10), class: 'tl-jump' }, svg);
        var lo = Math.min(pts[0], pts[1]), hi = Math.max(pts[0], pts[1]);
        var d = Math.round((val(hi) - val(lo)) * 100) / 100;
        out.innerHTML = 'From <b>' + fmt(val(lo)) + '</b> to <b>' + fmt(val(hi)) + '</b> is a jump of <b>' + fmt(d) + '</b>. Tap again to start over.';
      } else if (pts.length === 1) out.innerHTML = 'That point is at <b>' + fmt(val(pts[0])) + '</b>. Tap again to place a second point.';
      else out.innerHTML = 'Each small mark on this line is worth <b>' + fmt(cur.minor) + '</b>. Tap the line to place a point.';
      bar.querySelectorAll('button').forEach(function (b, i) { b.classList.toggle('on', P[i] === cur); });
    }
    svg.addEventListener('click', function (e) {
      var p = pt(svg, e), i = Math.round((p.x - X0) / W * cur.n);
      if (i < 0 || i > cur.n) return;
      if (pts.length === 2) pts = [];
      pts.push(i); draw();
    });
    box.appendChild(bar); box.appendChild(svg); box.appendChild(out);
    draw();
  }

  /* ---------- multiplication grid ---------- */
  function grid() {
    var N = 12, hide = false, squares = false;
    var tools = h('p', 'tl-presets');
    var bh = h('button', 'btn ghost sm', '🙈 Hide answers'), bs = h('button', 'btn ghost sm', '⬛ Show square numbers');
    bh.type = bs.type = 'button'; tools.appendChild(bh); tools.appendChild(bs);
    var wrap = h('div', 'tl-gridwrap'), t = h('table', 'tl-grid'), out = h('p', 'tl-out', 'Tap a square to see its fact.');
    var html = '<thead><tr><th scope="col">×</th>';
    for (var c = 1; c <= N; c++) html += '<th scope="col">' + c + '</th>';
    html += '</tr></thead><tbody>';
    for (var r = 1; r <= N; r++) {
      html += '<tr><th scope="row">' + r + '</th>';
      for (c = 1; c <= N; c++) html += '<td data-r="' + r + '" data-c="' + c + '" tabindex="0"' + (r === c ? ' class="sq"' : '') + '><span>' + r * c + '</span></td>';
      html += '</tr>';
    }
    t.innerHTML = html + '</tbody>';
    wrap.appendChild(t);
    function pick(td) {
      var r = +td.getAttribute('data-r'), c = +td.getAttribute('data-c'), p = r * c;
      t.querySelectorAll('td').forEach(function (x) {
        var xr = +x.getAttribute('data-r'), xc = +x.getAttribute('data-c');
        x.classList.toggle('lit', (xr === r && xc <= c) || (xc === c && xr <= r));
        x.classList.toggle('pick', x === td);
        if (x === td) x.classList.add('shown');
      });
      out.innerHTML = '<b>' + r + ' × ' + c + ' = ' + p + '</b>' + (r !== c ? ' and ' + c + ' × ' + r + ' = ' + p + ' too.' : ', a square number.') +
        ' So ' + p + ' ÷ ' + c + ' = ' + r + (r !== c ? ' and ' + p + ' ÷ ' + r + ' = ' + c : '') + '.';
    }
    t.addEventListener('click', function (e) { var td = e.target.closest('td'); if (td) pick(td); });
    t.addEventListener('keydown', function (e) { var td = e.target.closest('td'); if (td && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); pick(td); } });
    bh.addEventListener('click', function () {
      hide = !hide; t.classList.toggle('hide', hide);
      t.querySelectorAll('td.shown').forEach(function (x) { x.classList.remove('shown'); });
      bh.textContent = hide ? '👀 Show answers' : '🙈 Hide answers';
      out.textContent = hide ? 'Answers hidden. Say the answer, then tap the square to check.' : 'Tap a square to see its fact.';
    });
    bs.addEventListener('click', function () { squares = !squares; t.classList.toggle('squares', squares); bs.classList.toggle('on', squares); });
    box.appendChild(tools); box.appendChild(wrap); box.appendChild(out);
  }

  /* ---------- unit converter ---------- */
  function converter() {
    /* factor = how many of the base unit in one of this unit. Exact legal definitions for imperial units. */
    var C = {
      Length: { base: 'm', u: [['mm', 'millimetres', .001], ['cm', 'centimetres', .01], ['m', 'metres', 1], ['km', 'kilometres', 1000],
        ['in', 'inches', .0254], ['ft', 'feet', .3048], ['yd', 'yards', .9144], ['mi', 'miles', 1609.344]] },
      Mass: { base: 'g', u: [['g', 'grams', 1], ['kg', 'kilograms', 1000], ['t', 'tonnes', 1e6],
        ['oz', 'ounces', 28.349523125], ['lb', 'pounds', 453.59237], ['st', 'stones', 6350.29318]] },
      Capacity: { base: 'ml', u: [['ml', 'millilitres', 1], ['cl', 'centilitres', 10], ['l', 'litres', 1000],
        ['pt', 'UK pints', 568.26125], ['gal', 'UK gallons', 4546.09]] },
      Time: { base: 's', u: [['s', 'seconds', 1], ['min', 'minutes', 60], ['h', 'hours', 3600], ['d', 'days', 86400], ['wk', 'weeks', 604800]] },
      Temperature: { base: 'C', u: [['°C', 'degrees Celsius'], ['°F', 'degrees Fahrenheit']] }
    };
    var kind = 'Length';
    var f = h('div', 'form tl-conv');
    var kinds = h('p', 'tl-presets');
    Object.keys(C).forEach(function (k) { var b = h('button', 'btn ghost sm', k); b.type = 'button'; b.addEventListener('click', function () { kind = k; fill(); }); kinds.appendChild(b); });
    var row = h('p', 'tl-convrow'), inp = h('input'), from = h('select'), to = h('select');
    inp.inputMode = 'decimal'; inp.value = '1'; inp.setAttribute('aria-label', 'Amount');
    from.setAttribute('aria-label', 'From unit'); to.setAttribute('aria-label', 'To unit');
    row.appendChild(inp); row.appendChild(from); row.appendChild(h('span', 'tl-to', 'to')); row.appendChild(to);
    var out = h('p', 'tl-out tl-big'), how = h('p', 'tl-how');
    f.appendChild(kinds); f.appendChild(row);
    function fill() {
      var u = C[kind].u;
      from.innerHTML = to.innerHTML = '';
      u.forEach(function (x, i) { from.appendChild(new Option(x[1] + ' (' + x[0] + ')', i)); to.appendChild(new Option(x[1] + ' (' + x[0] + ')', i)); });
      var d = { Length: [3, 2], Mass: [1, 0], Capacity: [2, 0], Time: [2, 1], Temperature: [0, 1] }[kind];
      from.value = d[0]; to.value = d[1];
      kinds.querySelectorAll('button').forEach(function (b) { b.classList.toggle('on', b.textContent === kind); });
      calc();
    }
    function nice(x) {
      if (!isFinite(x)) return { t: '?', exact: false };
      var r = Number(x.toPrecision(7)), t = Math.abs(r) >= 1e15 || (r !== 0 && Math.abs(r) < 1e-6) ? r.toExponential(4) : r.toLocaleString('en-GB', { maximumFractionDigits: 7 });
      return { t: t.replace('-', '−'), exact: Math.abs(r - x) < 1e-12 * Math.max(1, Math.abs(x)) };
    }
    function calc() {
      var raw = inp.value.replace(/,/g, '').replace('−', '-').trim(), v = parseFloat(raw);
      if (raw === '' || isNaN(v)) { out.textContent = 'Type a number to convert.'; how.textContent = ''; return; }
      var u = C[kind].u, a = u[+from.value], b = u[+to.value], res, rule;
      if (kind === 'Temperature') {
        if (a === b) { res = v; rule = 'Same unit: nothing to change.'; }
        else if (a[0] === '°C') { res = v * 9 / 5 + 32; rule = 'From °C to °F: multiply by 9, divide by 5, then add 32.'; }
        else { res = (v - 32) * 5 / 9; rule = 'From °F to °C: take away 32, multiply by 5, then divide by 9.'; }
      } else {
        res = v * a[2] / b[2];
        var ratio = a[2] / b[2], rn = nice(ratio), inv = nice(1 / ratio);
        if (a === b) rule = 'Same unit: nothing to change.';
        else if (ratio >= 1) rule = '1 ' + a[0] + ' = ' + rn.t + ' ' + b[0] + (rn.exact ? '' : ' (about)') + ', so <b>multiply</b> by ' + rn.t + '.';
        else rule = '1 ' + b[0] + ' = ' + inv.t + ' ' + a[0] + (inv.exact ? '' : ' (about)') + ', so <b>divide</b> by ' + inv.t + '.';
      }
      var n = nice(res), vin = nice(v);
      out.innerHTML = vin.t + ' ' + a[0] + ' ' + (n.exact ? '=' : '≈') + ' <b>' + n.t + ' ' + b[0] + '</b>';
      how.innerHTML = rule + (n.exact ? '' : ' (The answer is rounded.)');
    }
    [inp, from, to].forEach(function (e) { e.addEventListener('input', calc); e.addEventListener('change', calc); });
    box.appendChild(f); box.appendChild(out); box.appendChild(how);
    fill();
  }

  ({ 'protractor': protractor, 'fraction-wall': fractionWall, 'number-line': numberLine, 'multiplication-grid': grid, 'unit-converter': converter })[box.getAttribute('data-tool')]();
})();
