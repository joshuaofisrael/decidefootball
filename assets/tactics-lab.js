(function () {
  var dataEl = document.getElementById("lab-data");
  var pitch = document.getElementById("lab-pitch");
  if (!dataEl || !pitch) return;

  var data = JSON.parse(dataEl.textContent);
  var formSel = document.getElementById("lab-formation");
  var sitSel = document.getElementById("lab-situation");
  var optSel = document.getElementById("lab-option");
  var statusEl = document.getElementById("lab-status");
  var noteEl = document.getElementById("lab-situation-note");
  var optionsEl = document.getElementById("lab-options");
  var ourG = document.getElementById("lab-our");
  var oppG = document.getElementById("lab-opp");
  var arrowsG = document.getElementById("lab-arrows");

  var state = {
    formation: "4-3-3",
    situation: "protect",
    option: "",
    our: [],
    opp: [],
    selected: null
  };

  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }

  function clonePlayers(list) {
    return list.map(function (p) {
      return { n: p.n, x: p.x, y: p.y, role: p.role };
    });
  }

  function shiftPlayers(list, dy, ourSide) {
    return list.map(function (p) {
      var y = p.y + dy;
      if (p.n === 1) y = ourSide ? clamp(y, 122, 134) : clamp(y, 6, 16);
      else if (ourSide) y = clamp(y, 18, 132);
      else y = clamp(y, 8, 122);
      return { n: p.n, x: p.x, y: y, role: p.role };
    });
  }

  function mirrorOpp(shape, dy) {
    return shape.map(function (p) {
      return {
        n: p.n,
        x: 100 - p.x,
        y: p.n === 1 ? clamp(140 - p.y + dy, 6, 16) : clamp(140 - p.y + dy, 18, 122),
        role: p.role
      };
    });
  }

  function currentMatchup() {
    return data.matchups[state.formation + "|" + state.situation] || [];
  }

  function findOption(id) {
    var opts = currentMatchup();
    for (var i = 0; i < opts.length; i++) if (opts[i].id === id) return opts[i];
    return null;
  }

  function setStatus(msg) {
    if (statusEl) statusEl.textContent = msg || "";
  }

  function slugToSituation(slug) {
    var keys = data.order.situations;
    for (var i = 0; i < keys.length; i++) {
      if (data.situations[keys[i]].slug === slug || keys[i] === slug) return keys[i];
    }
    return "protect";
  }

  function readUrl() {
    var q = new URLSearchParams(location.search);
    var f = q.get("formation") || q.get("f");
    var s = q.get("situation") || q.get("s");
    var o = q.get("option") || q.get("o");
    if (f && data.formations[f]) state.formation = f;
    if (s) state.situation = slugToSituation(s);
    state.option = o || "";
  }

  function writeUrl() {
    var sit = data.situations[state.situation];
    var q = new URLSearchParams();
    q.set("formation", state.formation);
    q.set("situation", sit.slug);
    if (state.option) q.set("option", state.option);
    var next = location.pathname + "?" + q.toString();
    if (location.pathname + location.search !== next) history.replaceState(null, "", next);
  }

  function applySituationShape() {
    var sit = data.situations[state.situation];
    state.our = shiftPlayers(clonePlayers(data.formations[state.formation].players), sit.ourShift, true);
    var oppShape = data.opponents[sit.opponent] || data.opponents["4-3-3"];
    state.opp = mirrorOpp(oppShape, sit.oppShift);
  }

  function applyOptionMoves() {
    var opt = findOption(state.option);
    if (!opt) return;
    state.our.forEach(function (p) {
      var mv = opt.moves[String(p.n)];
      if (mv) { p.x = mv[0]; p.y = mv[1]; }
    });
  }

  function separateCounters() {
    var all = state.our.concat(state.opp);
    var i, j, a, b, dx, dy, dist, push, iter;
    for (iter = 0; iter < 8; iter++) {
      for (i = 0; i < all.length; i++) {
        for (j = i + 1; j < all.length; j++) {
          a = all[i]; b = all[j];
          dx = b.x - a.x; dy = b.y - a.y;
          dist = Math.sqrt(dx * dx + dy * dy) || 0.01;
          if (dist >= 8.4) continue;
          push = (8.4 - dist) / 2;
          dx = dx / dist; dy = dy / dist;
          if (a.n !== 1) { a.x = clamp(a.x - dx * push, 6, 94); a.y = clamp(a.y - dy * push, 6, 134); }
          if (b.n !== 1) { b.x = clamp(b.x + dx * push, 6, 94); b.y = clamp(b.y + dy * push, 6, 134); }
        }
      }
    }
  }

  function svgPoint(evt) {
    var pt = pitch.createSVGPoint();
    var src = evt.touches ? evt.touches[0] : evt;
    pt.x = src.clientX;
    pt.y = src.clientY;
    var ctm = pitch.getScreenCTM();
    if (!ctm) return { x: 50, y: 70 };
    var p = pt.matrixTransform(ctm.inverse());
    return { x: clamp(p.x, 6, 94), y: clamp(p.y, 6, 134) };
  }

  function counter(p, side) {
    var g = document.createElementNS("http://www.w3.org/2000/svg", "g");
    g.setAttribute("class", "lab-counter lab-" + side);
    g.setAttribute("data-side", side);
    g.setAttribute("data-n", String(p.n));
    g.setAttribute("transform", "translate(" + p.x + " " + p.y + ")");
    g.setAttribute("tabindex", "0");
    g.setAttribute("role", "button");
    g.setAttribute("aria-label", (side === "our" ? "Your " : "Opponent ") + p.role + " number " + p.n);
    var c = document.createElementNS("http://www.w3.org/2000/svg", "circle");
    c.setAttribute("r", "4.1");
    var t = document.createElementNS("http://www.w3.org/2000/svg", "text");
    t.setAttribute("text-anchor", "middle");
    t.setAttribute("dominant-baseline", "central");
    t.setAttribute("font-size", "3.3");
    t.setAttribute("font-weight", "700");
    t.textContent = String(p.n);
    g.appendChild(c);
    g.appendChild(t);
    return g;
  }

  function drawArrows() {
    while (arrowsG.firstChild) arrowsG.removeChild(arrowsG.firstChild);
    var opt = findOption(state.option);
    if (!opt) return;
    var base = shiftPlayers(clonePlayers(data.formations[state.formation].players), data.situations[state.situation].ourShift, true);
    Object.keys(opt.moves).forEach(function (n) {
      var from = null;
      var dest = null;
      for (var i = 0; i < base.length; i++) if (String(base[i].n) === String(n)) from = base[i];
      for (var k = 0; k < state.our.length; k++) if (String(state.our[k].n) === String(n)) dest = state.our[k];
      if (!from || !dest) return;
      var dx = dest.x - from.x, dy = dest.y - from.y, len = Math.sqrt(dx * dx + dy * dy) || 1;
      if (len < 7) return;
      var pad = Math.min(5.6, len / 2.4);
      var line = document.createElementNS("http://www.w3.org/2000/svg", "line");
      line.setAttribute("x1", from.x + dx / len * pad);
      line.setAttribute("y1", from.y + dy / len * pad);
      line.setAttribute("x2", dest.x - dx / len * pad);
      line.setAttribute("y2", dest.y - dy / len * pad);
      line.setAttribute("class", "lab-arrow");
      line.setAttribute("marker-end", "url(#lab-arrowhead)");
      arrowsG.appendChild(line);
    });
  }

  function renderCounters() {
    while (ourG.firstChild) ourG.removeChild(ourG.firstChild);
    while (oppG.firstChild) oppG.removeChild(oppG.firstChild);
    state.opp.forEach(function (p) { oppG.appendChild(counter(p, "opp")); });
    state.our.forEach(function (p) { ourG.appendChild(counter(p, "our")); });
    drawArrows();
    highlight();
  }

  function highlight() {
    var nodes = pitch.querySelectorAll(".lab-counter");
    for (var i = 0; i < nodes.length; i++) {
      var on = state.selected && nodes[i].getAttribute("data-side") === state.selected.side && nodes[i].getAttribute("data-n") === String(state.selected.n);
      nodes[i].classList.toggle("is-selected", !!on);
    }
  }

  function playerRef(side, n) {
    var list = side === "our" ? state.our : state.opp;
    for (var i = 0; i < list.length; i++) if (list[i].n === n) return list[i];
    return null;
  }

  function moveSelected(dx, dy) {
    if (!state.selected) return;
    var p = playerRef(state.selected.side, state.selected.n);
    if (!p) return;
    p.x = clamp(p.x + dx, 6, 94);
    p.y = clamp(p.y + dy, 6, 134);
    renderCounters();
    var node = pitch.querySelector('.lab-counter[data-side="' + state.selected.side + '"][data-n="' + state.selected.n + '"]');
    if (node) node.focus();
  }

  function fillOptions() {
    var opts = currentMatchup();
    optSel.innerHTML = "";
    var blank = document.createElement("option");
    blank.value = "";
    blank.textContent = "Starting shape";
    optSel.appendChild(blank);
    opts.forEach(function (o, i) {
      var el = document.createElement("option");
      el.value = o.id;
      el.textContent = (i + 1) + ". " + o.title;
      optSel.appendChild(el);
    });
    if (state.option && !findOption(state.option)) state.option = "";
    optSel.value = state.option;
    var html = "";
    opts.forEach(function (o) {
      var pr = data.principles[o.principle];
      html += '<article class="lab-opt' + (state.option === o.id ? " is-on" : "") + '" data-option="' + o.id + '">';
      html += "<h3>" + o.title + "</h3>";
      html += "<p>" + o.why + "</p>";
      html += "<p><strong>Tradeoff.</strong> " + o.tradeoff + "</p>";
      html += '<p class="lab-pr"><a href="#' + pr.id + '">' + pr.name + "</a></p>";
      html += '<p><button type="button" class="lab-apply" data-option="' + o.id + '">Show this movement</button></p>';
      html += "</article>";
    });
    optionsEl.innerHTML = html;
  }

  function refresh(keepPositions) {
    formSel.value = state.formation;
    sitSel.value = state.situation;
    noteEl.textContent = data.situations[state.situation].note + " " + data.formations[state.formation].note;
    if (!keepPositions) {
      applySituationShape();
      applyOptionMoves();
      separateCounters();
    }
    fillOptions();
    renderCounters();
    writeUrl();
  }

  function bindDrag() {
    var drag = null;
    function start(evt) {
      var g = evt.target.closest ? evt.target.closest(".lab-counter") : null;
      if (!g) return;
      drag = { side: g.getAttribute("data-side"), n: Number(g.getAttribute("data-n")) };
      state.selected = drag;
      highlight();
      if (g.focus) g.focus();
      evt.preventDefault();
      if (g.setPointerCapture && evt.pointerId != null) g.setPointerCapture(evt.pointerId);
    }
    function move(evt) {
      if (!drag) return;
      evt.preventDefault();
      var p = playerRef(drag.side, drag.n);
      if (!p) return;
      var pt = svgPoint(evt);
      p.x = pt.x;
      p.y = pt.y;
      var g = pitch.querySelector('.lab-counter[data-side="' + drag.side + '"][data-n="' + drag.n + '"]');
      if (g) g.setAttribute("transform", "translate(" + p.x + " " + p.y + ")");
    }
    function end() { drag = null; }
    pitch.addEventListener("pointerdown", start);
    pitch.addEventListener("pointermove", move);
    pitch.addEventListener("pointerup", end);
    pitch.addEventListener("pointercancel", end);
  }

  function download(filename, blob) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }

  function exportSvg() {
    var clone = pitch.cloneNode(true);
    clone.removeAttribute("tabindex");
    clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
    var style = document.createElementNS("http://www.w3.org/2000/svg", "style");
    style.textContent = ".lab-our circle{fill:#0b1f3a;stroke:#fff;stroke-width:.4}.lab-opp circle{fill:#9a3412;stroke:#fff;stroke-width:.4}.lab-counter text{fill:#fff;font-family:system-ui,sans-serif}.lab-arrow{stroke:#1a7f37;stroke-width:.7;stroke-dasharray:1.6 1.1}";
    clone.insertBefore(style, clone.firstChild);
    var xml = '<?xml version="1.0" encoding="UTF-8"?>\n' + new XMLSerializer().serializeToString(clone);
    download("formation-matchup.svg", new Blob([xml], { type: "image/svg+xml;charset=utf-8" }));
    setStatus("SVG downloaded.");
  }

  function exportPng() {
    var clone = pitch.cloneNode(true);
    clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
    var style = document.createElementNS("http://www.w3.org/2000/svg", "style");
    style.textContent = ".lab-our circle{fill:#0b1f3a;stroke:#fff;stroke-width:.4}.lab-opp circle{fill:#9a3412;stroke:#fff;stroke-width:.4}.lab-counter text{fill:#fff;font-family:system-ui,sans-serif}.lab-arrow{stroke:#1a7f37;stroke-width:.7}";
    clone.insertBefore(style, clone.firstChild);
    var xml = new XMLSerializer().serializeToString(clone);
    var img = new Image();
    var url = URL.createObjectURL(new Blob([xml], { type: "image/svg+xml;charset=utf-8" }));
    img.onload = function () {
      var canvas = document.createElement("canvas");
      canvas.width = 800;
      canvas.height = 1120;
      var ctx = canvas.getContext("2d");
      ctx.fillStyle = "#dcead6";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
      canvas.toBlob(function (blob) {
        if (blob) download("formation-matchup.png", blob);
        URL.revokeObjectURL(url);
        setStatus("PNG downloaded.");
      }, "image/png");
    };
    img.onerror = function () {
      URL.revokeObjectURL(url);
      setStatus("PNG export failed in this browser. The SVG download still works.");
    };
    img.src = url;
  }

  formSel.addEventListener("change", function () {
    state.formation = formSel.value;
    state.option = "";
    refresh(false);
  });
  sitSel.addEventListener("change", function () {
    state.situation = sitSel.value;
    state.option = "";
    refresh(false);
  });
  optSel.addEventListener("change", function () {
    state.option = optSel.value;
    refresh(false);
  });
  optionsEl.addEventListener("click", function (evt) {
    var btn = evt.target.closest(".lab-apply");
    if (!btn) return;
    state.option = btn.getAttribute("data-option");
    refresh(false);
  });
  document.getElementById("lab-reset").addEventListener("click", function () {
    state.option = "";
    refresh(false);
    setStatus("Counters reset to the starting shape.");
  });
  document.getElementById("lab-copy").addEventListener("click", function () {
    writeUrl();
    var href = location.href;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(href).then(function () { setStatus("Link copied."); }, function () { setStatus(href); });
    } else {
      setStatus(href);
    }
  });
  document.getElementById("lab-svg").addEventListener("click", exportSvg);
  document.getElementById("lab-png").addEventListener("click", exportPng);

  function onArrow(evt) {
    if (!state.selected) return;
    var step = evt.shiftKey ? 4 : 2;
    if (evt.key === "ArrowLeft") { evt.preventDefault(); moveSelected(-step, 0); }
    else if (evt.key === "ArrowRight") { evt.preventDefault(); moveSelected(step, 0); }
    else if (evt.key === "ArrowUp") { evt.preventDefault(); moveSelected(0, -step); }
    else if (evt.key === "ArrowDown") { evt.preventDefault(); moveSelected(0, step); }
  }
  document.addEventListener("keydown", function (evt) {
    if (!state.selected) return;
    var t = evt.target;
    if (t && (t.tagName === "INPUT" || t.tagName === "SELECT" || t.tagName === "TEXTAREA")) return;
    var onBoard = t === pitch || (t && t.closest && t.closest("#lab-pitch"));
    if (!onBoard) return;
    onArrow(evt);
  });
  pitch.addEventListener("focusin", function (evt) {
    var g = evt.target.closest ? evt.target.closest(".lab-counter") : null;
    if (!g) return;
    state.selected = { side: g.getAttribute("data-side"), n: Number(g.getAttribute("data-n")) };
    highlight();
  });

  bindDrag();
  readUrl();
  refresh(false);
})();
