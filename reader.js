(function(){
  "use strict";

  /* ---------- theme ---------- */
  var root = document.documentElement;
  try{
    var saved = localStorage.getItem("vks-theme");
    if (saved) root.setAttribute("data-theme", saved);
  }catch(e){}
  document.getElementById("themeToggle").addEventListener("click", function(){
    var cur = root.getAttribute("data-theme");
    var next = cur === "dark" ? "light" : (cur === "light" ? null : (
      matchMedia("(prefers-color-scheme: dark)").matches ? "light" : "dark"
    ));
    if (next) root.setAttribute("data-theme", next); else root.removeAttribute("data-theme");
    try{ localStorage.setItem("vks-theme", next || ""); }catch(e){}
  });

  var app = document.getElementById("app");
  var indexRowsCache = null;

  function escapeHtml(s){
    return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
  }
  function inlineFmt(s){
    s = escapeHtml(s);
    s = s.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
    return s;
  }

  /* ---------- INDEX.md parsing ---------- */
  function parseIndex(md){
    var rows = [];
    var re = /^\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*\[lien\]\(([^)]+)\)\s*\|/gm;
    var m;
    while ((m = re.exec(md))){
      rows.push({date:m[1], categoryLabel:m[2].trim(), title:m[3].trim(), path:m[4].trim()});
    }
    return rows;
  }

  function ensureIndexRows(cb){
    if (indexRowsCache){ cb(indexRowsCache); return; }
    fetch("INDEX.md").then(function(r){ return r.text(); }).then(function(md){
      indexRowsCache = parseIndex(md);
      cb(indexRowsCache);
    }).catch(function(){ cb([]); });
  }

  /* ---------- hero starfield ---------- */
  var STARS = [
    {x:24,y:18,r:1.1,d:"0s"},   {x:80,y:52,r:.8,d:".6s"},  {x:140,y:14,r:1.3,d:"1.4s"},
    {x:190,y:70,r:.9,d:".2s"},  {x:250,y:30,r:1.1,d:"1.8s"},{x:310,y:60,r:.8,d:".9s"},
    {x:360,y:20,r:1.2,d:"2.4s"},{x:410,y:75,r:.9,d:".4s"}, {x:460,y:40,r:1.0,d:"1.1s"},
    {x:510,y:65,r:.8,d:"2.0s"}, {x:555,y:22,r:1.2,d:".7s"},{x:590,y:55,r:.9,d:"1.6s"},
    {x:60,y:85,r:.7,d:"2.2s"},  {x:230,y:90,r:.8,d:"1.3s"}
  ];
  function starfieldSvg(){
    var circles = STARS.map(function(s){
      return '<circle cx="' + s.x + '" cy="' + s.y + '" r="' + s.r + '" style="animation-delay:' + s.d + '"></circle>';
    }).join("");
    return '<svg class="starfield" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true">' + circles + "</svg>";
  }

  /* ---------- article .md -> HTML ---------- */
  function renderArticle(md, meta){
    meta = meta || {};
    var blocks = md.replace(/\r\n/g,"\n").split(/\n\s*\n/).map(function(b){ return b.trim(); }).filter(Boolean);
    var editionLine = "";
    var sections = [];
    var current = null;
    var sourcesRaw = null;
    var wordCount = 0;

    blocks.forEach(function(b){
      if (b.indexOf("## ") === 0){
        var heading = b.slice(3);
        var idx = sections.length;
        if (idx === 0){
          current = {eyebrow:"Le fait", title:heading, subtitle:null, blocks:[]};
        } else {
          var m = heading.match(/^([^:：]+)[:：]\s*(.+)$/);
          current = {eyebrow: m ? m[1].trim() : heading, subtitle: m ? m[2].trim() : null, blocks:[]};
        }
        sections.push(current);
        return;
      }
      if (b.indexOf("# ") === 0){
        editionLine = b.slice(2);
        return;
      }
      if (b.charAt(0) === "*" && b.charAt(b.length-1) === "*"){
        sourcesRaw = b.slice(1,-1);
        return;
      }
      if (current){
        current.blocks.push(b);
        wordCount += b.split(/\s+/).filter(Boolean).length;
      }
    });

    var readMin = Math.max(1, Math.round(wordCount / 200));

    var emIdx = editionLine.lastIndexOf("—");
    var dateLabel = emIdx >= 0 ? editionLine.slice(emIdx+1).trim() : editionLine.trim();
    var metaParts = [];
    if (dateLabel) metaParts.push(dateLabel);
    if (meta.category) metaParts.push(meta.category);
    metaParts.push(readMin + " min de lecture");

    var html = "";
    html += '<div class="article-hero">' + starfieldSvg() + '<span class="eyebrow">Veille Kalam &amp; Science</span>';
    html += "<h1>" + inlineFmt(sections[0] ? sections[0].title : editionLine) + "</h1>";
    if (metaParts.length){
      html += '<div class="hero-meta">' + metaParts.map(function(p, i){
        return (i ? '<span class="dot">·</span>' : "") + "<span>" + escapeHtml(p) + "</span>";
      }).join("") + "</div>";
    }
    html += "</div>";

    var classNames = ["fait", "kalam", "pont", "synthese"];
    sections.forEach(function(sec, i){
      var cls = classNames[i] || "pont";
      html += '<section class="' + cls + '">';
      html += '<span class="eyebrow">' + escapeHtml(sec.eyebrow) + "</span>";
      if (i > 0 && sec.subtitle) html += "<h2>" + inlineFmt(sec.subtitle) + "</h2>";
      sec.blocks.forEach(function(b){ html += "<p>" + inlineFmt(b) + "</p>"; });
      html += "</section>";
    });

    if (sourcesRaw !== null){
      html += '<hr class="rule">';
      html += '<div class="sources"><span class="label">Sources citées</span><p>' + inlineFmt(sourcesRaw) + "</p></div>";
    }

    if (meta.prev || meta.next){
      html += '<nav class="article-nav">';
      html += meta.prev
        ? '<a href="#/read/' + encodeURIComponent(meta.prev.path) + '"><span class="label">&larr; Précédent</span><span>' + escapeHtml(meta.prev.title) + "</span></a>"
        : "<span></span>";
      html += meta.next
        ? '<a href="#/read/' + encodeURIComponent(meta.next.path) + '" class="next"><span class="label">Suivant &rarr;</span><span>' + escapeHtml(meta.next.title) + "</span></a>"
        : "<span></span>";
      html += "</nav>";
    }

    return html;
  }

  /* ---------- reveal sections on scroll ----------
     Pas d'IntersectionObserver ici : sur un flick mobile rapide, une
     section peut passer de "sous l'ecran" a "au-dessus de l'ecran" entre
     deux relevés sans jamais franchir le seuil d'intersection au passage,
     l'observer ne declenche alors aucun callback pour elle et elle reste
     invisible pour toujours (constate en test). On verifie plutot la
     position reelle a chaque tick de scroll deja throttle pour la tasse. */
  var revealPending = [];
  function revealTick(){
    if (!revealPending.length) return;
    var vh = window.innerHeight;
    revealPending = revealPending.filter(function(s){
      var r = s.getBoundingClientRect();
      if (r.top < vh * .85 || r.bottom <= 0){
        s.classList.add("vks-visible");
        return false;
      }
      return true;
    });
  }
  function setupReveal(container){
    revealPending = [];
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var sections = container.querySelectorAll("section");
    if (!sections.length) return;
    sections.forEach(function(s){ s.classList.add("vks-reveal"); });
    revealPending = Array.prototype.slice.call(sections);
    revealTick();
  }

  /* ---------- scroll -> coffee cup ---------- */
  var cupwrap = document.getElementById("cupwrap");
  var liquid = document.getElementById("liquid");
  var CUP_TOP = 0, CUP_BOTTOM = 40;

  function updateCup(){
    var doc = document.documentElement;
    var max = doc.scrollHeight - doc.clientHeight;
    var progress = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    var remaining = 1 - progress;
    var h = CUP_BOTTOM * remaining;
    liquid.setAttribute("y", CUP_TOP + (CUP_BOTTOM - h));
    liquid.setAttribute("height", h);
  }
  var ticking = false;
  window.addEventListener("scroll", function(){
    if (!ticking){
      requestAnimationFrame(function(){ updateCup(); revealTick(); ticking = false; });
      ticking = true;
    }
  }, {passive:true});

  /* ---------- views ---------- */
  function viewIndex(){
    cupwrap.hidden = true;
    app.innerHTML =
      '<div class="hero">' + starfieldSvg() + '<span class="eyebrow">Lecture du matin</span>' +
      "<h1>Veille Kalam &amp; Science</h1>" +
      "<p>Un fait scientifique par numéro, relu à la lumière du kalam ash'arite. À lire avec le premier café.</p></div>" +
      '<div class="wrap"><div class="filters" id="filters"></div><div id="list"></div></div>';

    ensureIndexRows(function(rows){
      var list = document.getElementById("list");
      var filters = document.getElementById("filters");
      if (!rows.length){
        list.innerHTML = '<div class="empty">Aucun numéro pour le moment, ou INDEX.md est inaccessible depuis cette page.</div>';
        return;
      }
      var cats = [];
      rows.forEach(function(r){ if (cats.indexOf(r.categoryLabel) === -1) cats.push(r.categoryLabel); });

      var activeCat = null;
      filters.innerHTML = '<button class="chip" data-cat="" aria-pressed="true">Tout</button>' +
        cats.map(function(c){ return '<button class="chip" data-cat="'+escapeHtml(c)+'" aria-pressed="false">'+escapeHtml(c)+"</button>"; }).join("") +
        '<button class="chip chip-random" id="randomBtn" type="button">Au hasard</button>';

      function draw(){
        var byCat = {};
        rows.forEach(function(r){
          if (activeCat && r.categoryLabel !== activeCat) return;
          (byCat[r.categoryLabel] = byCat[r.categoryLabel] || []).push(r);
        });
        var out = "";
        var i = 0;
        Object.keys(byCat).forEach(function(cat){
          out += '<div class="group-label">' + escapeHtml(cat) + "</div>";
          byCat[cat].forEach(function(r){
            out += '<a class="card" style="--i:' + i + '" href="#/read/' + encodeURIComponent(r.path) + '">' +
              '<div class="meta"><span>' + r.date + '</span><span class="dot">·</span><span>' + escapeHtml(r.categoryLabel) + "</span></div>" +
              "<h3>" + escapeHtml(r.title) + "</h3></a>";
            i++;
          });
        });
        list.innerHTML = out || '<div class="empty">Rien dans cette catégorie.</div>';
      }
      draw();
      filters.addEventListener("click", function(e){
        var randomBtn = e.target.closest("#randomBtn");
        if (randomBtn){
          var pick = rows[Math.floor(Math.random() * rows.length)];
          location.hash = "#/read/" + encodeURIComponent(pick.path);
          return;
        }
        var btn = e.target.closest(".chip");
        if (!btn) return;
        [].forEach.call(filters.querySelectorAll(".chip:not(.chip-random)"), function(c){ c.setAttribute("aria-pressed","false"); });
        btn.setAttribute("aria-pressed","true");
        activeCat = btn.getAttribute("data-cat") || null;
        draw();
      });
    });
  }

  function viewReader(requestedPath){
    app.innerHTML = '<div class="reader"><a class="backlink" href="#/">&larr; Tous les numéros</a><div class="article" id="article">Chargement…</div></div>';
    cupwrap.hidden = false;
    updateCup();

    /* Seuls les chemins listés dans INDEX.md sont charges : la route ne sert
       pas de proxy fetch() generique pilote par l'URL. */
    ensureIndexRows(function(rows){
      var i = -1;
      var hit = null;
      for (var k = 0; k < rows.length; k++){
        if (rows[k].path === requestedPath){ hit = rows[k]; i = k; break; }
      }
      if (!hit){
        document.getElementById("article").innerHTML = '<p class="empty">Article introuvable.</p>';
        cupwrap.hidden = true;
        return;
      }
      /* rows va du plus recent au plus ancien : "precedent" (chronologiquement
         plus ancien) est l'index suivant, "suivant" (plus recent) l'index avant. */
      var meta = { category: hit.categoryLabel, prev: rows[i+1] || null, next: i > 0 ? rows[i-1] : null };
      fetch(hit.path).then(function(r){
        if (!r.ok) throw new Error("not found");
        return r.text();
      }).then(function(md){
        var articleEl = document.getElementById("article");
        articleEl.innerHTML = renderArticle(md, meta);
        setupReveal(articleEl);
        updateCup();
      }).catch(function(){
        document.getElementById("article").innerHTML = '<p class="empty">Article introuvable.</p>';
        cupwrap.hidden = true;
      });
    });
  }

  function route(){
    var hash = location.hash || "#/";
    var m = hash.match(/^#\/read\/(.+)$/);
    if (m){ viewReader(decodeURIComponent(m[1])); }
    else { viewIndex(); }
    window.scrollTo(0,0);
  }
  window.addEventListener("hashchange", route);
  route();
})();
