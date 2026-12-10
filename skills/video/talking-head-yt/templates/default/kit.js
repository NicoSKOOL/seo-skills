/* Default kit motion helpers. Every helper only adds seekable tweens to the
   timeline it is given. No clocks; randomness is seeded. */
(function () {
  function rng(seed) {
    var s = seed >>> 0 || 1;
    return function () {
      s = (s * 1664525 + 1013904223) >>> 0;
      return s / 4294967296;
    };
  }
  var KIT = {
    /* house entrance: rise 54 px + fade, 1 s, power2.out */
    rise: function (tl, targets, t, o) {
      o = o || {};
      tl.fromTo(
        targets,
        { opacity: 0, y: o.y == null ? 54 : o.y },
        { opacity: o.to == null ? 1 : o.to, y: 0, duration: o.d || 1, ease: "power2.out", stagger: o.stagger || 0 },
        t,
      );
    },
    /* exit: opacity to 0 with a small blur, 0.3 s */
    out: function (tl, targets, t) {
      tl.to(targets, { opacity: 0, filter: "blur(6px)", duration: 0.3, ease: "power2.in" }, t);
    },
    /* dim to lit */
    light: function (tl, targets, t, o) {
      o = o || {};
      tl.fromTo(targets, { opacity: o.from == null ? 0.35 : o.from }, { opacity: 1, duration: o.d || 0.35, ease: "power2.out", stagger: o.stagger || 0 }, t);
    },
    /* idle drift: about 3 px and 0.7 deg wander, 1.1 to 1.9 s per move, seeded per element */
    drift: function (tl, els, from, to, seed) {
      els.forEach(function (el, i) {
        var r = rng((seed || 7) * 131 + i * 977);
        var t = from + r() * 0.4;
        while (t < to) {
          var d = 1.1 + r() * 0.8;
          tl.to(el, { x: (r() - 0.5) * 6, y: (r() - 0.5) * 6, rotation: (r() - 0.5) * 1.4, duration: Math.min(d, to - t), ease: "sine.inOut" }, t);
          t += d;
        }
      });
    },
    /* title per word: each .w rises on its own cue */
    words: function (tl, root, sel, times) {
      var ws = root.querySelectorAll(sel + " .w");
      ws.forEach(function (w, i) {
        tl.fromTo(w, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "power2.out" }, times[Math.min(i, times.length - 1)] + (i >= times.length ? (i - times.length + 1) * 0.12 : 0));
      });
    },
    type: function (tl, el, text, t, cps) {
      var o = { n: 0 };
      el.textContent = "";
      tl.to(o, { n: text.length, duration: text.length * (cps || 0.035), ease: "none", onUpdate: function () { el.textContent = text.slice(0, Math.round(o.n)); } }, t);
    },
    count: function (tl, el, from, to, t, d) {
      var o = { v: from };
      el.textContent = Math.round(from).toLocaleString("en-US");
      tl.to(o, { v: to, duration: d, ease: "power2.out", onUpdate: function () { el.textContent = Math.round(o.v).toLocaleString("en-US"); } }, t);
    },
    /* chips over the face, re-centred as each arrives. items: [{el, w, at}] */
    chips: function (tl, items, out) {
      var GAP = 24;
      function xs(n) {
        var total = 0, res = [], i;
        for (i = 0; i < n; i++) total += items[i].w + (i ? GAP : 0);
        var x = (1920 - total) / 2;
        for (i = 0; i < n; i++) { res.push(x); x += items[i].w + GAP; }
        return res;
      }
      items.forEach(function (it, i) {
        var pos = xs(i + 1);
        it.el.style.width = it.w + "px";
        tl.fromTo(it.el, { opacity: 0, x: pos[i], y: 54 }, { opacity: 1, x: pos[i], y: 0, duration: 0.8, ease: "power2.out" }, it.at);
        for (var j = 0; j < i; j++) tl.to(items[j].el, { x: pos[j], duration: 0.5, ease: "power2.out" }, it.at);
      });
      KIT.out(tl, items.map(function (it) { return it.el; }), out);
    },
  };
  window.KIT = KIT;
})();
