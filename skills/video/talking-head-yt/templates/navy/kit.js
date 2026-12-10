/* House style kit helpers. Every helper only adds seekable tweens to the
   timeline it is given: nothing here reads a clock or a random number. */
(function () {
  var EASE = "expo.out";
  function q(root, sel) {
    return typeof sel === "string" ? root.querySelector(sel) : sel;
  }
  var GLYPHS = ["·", "✢", "✳", "✶", "✻", "✽"];

  var KIT = {
    EASE: EASE,
    CORAL: "#34d6f7",
    GREEN: "#14c476",
    RED: "#ff5c7a",

    /* fade + small rise */
    rise: function (tl, targets, t, o) {
      o = o || {};
      tl.fromTo(
        targets,
        { opacity: 0, y: o.y == null ? 18 : o.y },
        { opacity: o.to == null ? 1 : o.to, y: 0, duration: o.d || 0.35, ease: EASE, stagger: o.stagger || 0 },
        t,
      );
    },
    /* dim (laid out) to lit */
    light: function (tl, targets, t, o) {
      o = o || {};
      tl.fromTo(
        targets,
        { opacity: o.from == null ? 0.3 : o.from },
        { opacity: 1, duration: o.d || 0.3, ease: "power3.out", stagger: o.stagger || 0 },
        t,
      );
    },
    /* type text into an element, one character at a time */
    type: function (tl, el, text, t, d) {
      var o = { n: 0 };
      el.textContent = "";
      tl.to(
        o,
        {
          n: text.length,
          duration: d,
          ease: "none",
          onUpdate: function () {
            el.textContent = text.slice(0, Math.round(o.n));
          },
        },
        t,
      );
    },
    /* type chunks, each starting on its own cue: [[text, time], ...] */
    typeCued: function (tl, el, chunks, cps) {
      var total = 0;
      var full = "";
      var keys = [];
      chunks.forEach(function (c) {
        var start = total;
        full += c[0];
        total += c[0].length;
        keys.push({ t: c[1], a: start, b: total, d: Math.min(c[2] || 9, c[0].length / (cps || 22)) });
      });
      var o = { n: 0 };
      el.textContent = "";
      keys.forEach(function (k) {
        tl.fromTo(
          o,
          { n: k.a },
          {
            n: k.b,
            duration: k.d,
            ease: "none",
            immediateRender: false,
            onUpdate: function () {
              el.textContent = full.slice(0, Math.round(o.n));
            },
          },
          k.t,
        );
      });
    },
    /* count a number into its final value */
    count: function (tl, el, from, to, t, d, fmt, ease) {
      var o = { v: from };
      fmt =
        fmt ||
        function (v) {
          return String(Math.round(v));
        };
      el.textContent = fmt(from);
      tl.to(
        o,
        {
          v: to,
          duration: d,
          ease: ease || "power3.out",
          onUpdate: function () {
            el.textContent = fmt(o.v);
          },
        },
        t,
      );
    },
    /* Claude spinner line: cycling glyph, elapsed seconds, token counter */
    spin: function (tl, line, t, d, o) {
      o = o || {};
      var g = line.querySelector(".g");
      var s = line.querySelector(".s");
      var k = line.querySelector(".k");
      var p = { v: 0 };
      tl.fromTo(line, { opacity: 0 }, { opacity: 1, duration: 0.15, ease: "power2.out" }, t);
      tl.to(
        p,
        {
          v: d,
          duration: d,
          ease: "none",
          onUpdate: function () {
            g.textContent = GLYPHS[Math.floor(p.v / 0.11) % GLYPHS.length];
            if (s) s.textContent = Math.floor((o.s0 || 0) + p.v * (o.srate || 1)) + "s";
            if (k) k.textContent = (((o.k0 || 0.2) + p.v * (o.krate || 0.6)).toFixed(1)) + "k";
          },
        },
        t,
      );
      if (!o.keep) tl.to(line, { opacity: 0, duration: 0.15, ease: "power2.in" }, t + d);
    },
    /* a row of up to three chips, re-centred as each one arrives.
       items: [{ el, w, at }], out: time everything leaves */
    chips: function (tl, items, out) {
      var GAP = 22;
      function xs(n) {
        var total = 0;
        for (var i = 0; i < n; i++) total += items[i].w + (i ? GAP : 0);
        var x = (1920 - total) / 2;
        var res = [];
        for (var j = 0; j < n; j++) {
          res.push(x);
          x += items[j].w + GAP;
        }
        return res;
      }
      items.forEach(function (it) {
        if (it.w) it.el.style.width = it.w + "px";
        else it.w = Math.round(it.el.offsetWidth) || 480;
      });
      // soft dark scrim behind the row (.chip-row::before reads --scrim)
      var row = items[0] && items[0].el.parentNode;
      if (row) {
        tl.fromTo(row, { "--scrim": 0 }, { "--scrim": 1, duration: 0.4, ease: "power2.out" }, Math.max(0, items[0].at - 0.1));
        tl.to(row, { "--scrim": 0, duration: 0.25, ease: "power2.in" }, out);
      }
      items.forEach(function (it, i) {
        var pos = xs(i + 1);
        tl.fromTo(
          it.el,
          { opacity: 0, x: pos[i], y: 20 },
          { opacity: 1, x: pos[i], y: 0, duration: 0.35, ease: EASE },
          it.at,
        );
        for (var j = 0; j < i; j++) {
          tl.to(items[j].el, { x: pos[j], duration: 0.4, ease: EASE }, it.at);
        }
      });
      tl.to(
        items.map(function (it) {
          return it.el;
        }),
        { opacity: 0, y: 10, duration: 0.2, ease: "power2.in" },
        out,
      );
    },
    q: q,
  };
  window.KIT = KIT;
})();
