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

  /* ---------- article .md -> HTML ---------- */
  function renderArticle(md, category){
    var blocks = md.replace(/\r\n/g,"\n").split(/\n\s*\n/).map(function(b){ return b.trim(); }).filter(Boolean);
    var editionLine = "";
    var sections = [];
    var current = null;
    var sourcesRaw = null;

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
      if (current) current.blocks.push(b);
    });

    var emIdx = editionLine.lastIndexOf("—");
    var dateLabel = emIdx >= 0 ? editionLine.slice(emIdx+1).trim() : editionLine.trim();
    var metaParts = [];
    if (dateLabel) metaParts.push(dateLabel);
    if (category) metaParts.push(category);

    var html = "";
    html += '<div class="article-hero"><span class="eyebrow">Veille Kalam &amp; Science</span>';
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

    return html;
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
      requestAnimationFrame(function(){ updateCup(); ticking = false; });
      ticking = true;
    }
  }, {passive:true});

  /* ---------- views ---------- */
  function viewIndex(){
    cupwrap.hidden = true;
    app.innerHTML =
      '<div class="hero"><span class="eyebrow">Lecture du matin</span>' +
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
        cats.map(function(c){ return '<button class="chip" data-cat="'+escapeHtml(c)+'" aria-pressed="false">'+escapeHtml(c)+"</button>"; }).join("");

      function draw(){
        var byCat = {};
        rows.forEach(function(r){
          if (activeCat && r.categoryLabel !== activeCat) return;
          (byCat[r.categoryLabel] = byCat[r.categoryLabel] || []).push(r);
        });
        var out = "";
        Object.keys(byCat).forEach(function(cat){
          out += '<div class="group-label">' + escapeHtml(cat) + "</div>";
          byCat[cat].forEach(function(r){
            out += '<a class="card" href="#/read/' + encodeURIComponent(r.path) + '">' +
              '<div class="meta"><span>' + r.date + '</span><span class="dot">·</span><span>' + escapeHtml(r.categoryLabel) + "</span></div>" +
              "<h3>" + escapeHtml(r.title) + "</h3></a>";
          });
        });
        list.innerHTML = out || '<div class="empty">Rien dans cette catégorie.</div>';
      }
      draw();
      filters.addEventListener("click", function(e){
        var btn = e.target.closest(".chip");
        if (!btn) return;
        [].forEach.call(filters.children, function(c){ c.setAttribute("aria-pressed","false"); });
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
      var hit = rows.filter(function(r){ return r.path === requestedPath; })[0];
      if (!hit){
        document.getElementById("article").innerHTML = '<p class="empty">Article introuvable.</p>';
        cupwrap.hidden = true;
        return;
      }
      fetch(hit.path).then(function(r){
        if (!r.ok) throw new Error("not found");
        return r.text();
      }).then(function(md){
        document.getElementById("article").innerHTML = renderArticle(md, hit.categoryLabel);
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
