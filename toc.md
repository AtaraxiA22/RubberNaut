---
layout: default
title: "Table of Contents"
permalink: /toc.html
---
<h1>Table of Contents</h1>
<p class="tocbar"><span class="lastread" hidden><a id="lastread-link" class="sortbtn toolbtn lastreadbtn" href="" title="Jump to the date you were last reading">Last Read</a></span> <button type="button" class="readsort toolbtn" id="sortread" data-sort="read-unread" title="Sort by read/unread - unread first, tap again to flip">&#8645; Un/Read</button> <button type="button" class="sortbtn toolbtn" data-mark="all-read" title="Mark every entry read">All read</button> <button type="button" class="sortbtn toolbtn" data-mark="all-unread" title="Mark every entry unread">All unread</button></p>
<div class="toctable">
<table class="toc" id="toctable">
<thead>
<tr>
  <th class="col-thumb"></th>
  <th class="col-title"><div class="toc-tools"><button type="button" class="readsort" id="sortdate" data-sort="title-desc" title="Sort by diary date - tap to flip direction">&#8645; Diary Date</button> <button type="button" class="readsort" id="sortpub" data-sort="pub-desc" title="Sort by post date - newest first, tap to flip">&#8645; Posted Date</button> <div class="tocsearch" role="search"><label class="vh" for="tocsearch">Search titles, diary dates, post dates, and teasers</label><input type="search" id="tocsearch" placeholder="Search TOC" title="Search titles, diary dates, post dates, and teasers" autocomplete="off" aria-controls="tocbody"/> <button type="button" class="sortbtn toolbtn" id="clearsearch" title="Clear search">Clear</button></div></div></th>
</tr>
</thead>
<tbody id="tocbody">
{% assign posts = site.journal | sort: "storydate" %}
{% for post in posts %}
<tr data-story="{{ post.storydate }}" data-pub="{{ post.postdate }}">
  <td class="col-thumb"><div class="thumbwrap">{% if post.image %}<a href="{{ post.url | relative_url }}" title="Open page"><img class="toc-thumb" src="{{ post.image | relative_url }}" alt="{{ post.title }}"/></a>{% else %}<a href="{{ post.url | relative_url }}" title="Open page"><img class="toc-thumb" src="{{ '/assets/img/toc-placeholder.png' | relative_url }}" alt=""/></a>{% endif %}<button type="button" class="readbadge" data-story="{{ post.storydate }}" title="Click to toggle read/unread">unread</button></div></td>
  <td class="col-title"><a href="{{ post.url | relative_url }}">{{ post.storydate }} - {{ post.title }}</a>{% if post.teaser %}<div class="teaser" title="{{ post.teaser | escape }} Post date {{ post.postdate | escape }}">{{ post.teaser }} <span class="teaser-postdate">Post date {{ post.postdate }}</span></div>{% endif %}</td>
</tr>
{% endfor %}
</tbody>
</table>
<p class="tocnoresults" id="tocnoresults" role="status" aria-live="polite" hidden>No matching entries.</p>
</div>
<script>
(function () {
  var tbody = document.getElementById('tocbody');
  if (!tbody) return;
  function getCookie(name) {
    var m = new RegExp('(?:^|;\\s*)' + name + '=([^;]*)').exec(document.cookie);
    return m ? decodeURIComponent(m[1]) : '';
  }
  function setCookie(name, value) {
    document.cookie = name + '=' + encodeURIComponent(value) + ';path=/;max-age=31536000';
  }
  var SORTS = {
    /* v03.95: the StoryDate column is gone; the Title text begins with the storydate,
       so sorting by data-story is exactly sorting by the (date-prefixed) title */
    'title-desc': ['data-story', true],
    'title-asc': ['data-story', false],
    'pub-desc': ['data-pub', true],
    'pub-asc': ['data-pub', false],
    /* v03.104: read/unread sorts use the synthetic __read key (row's is-read class) */
    'read-unread': ['__read', false],
    'read-read': ['__read', true]
  };
  function paintToggle(mode, id, firstMode, secondMode, label) {
    var button = document.getElementById(id);
    if (!button) return;
    var state = mode === firstMode ? 1 : mode === secondMode ? 2 : 0;
    button.classList.toggle('active', state !== 0);
    button.textContent = (state === 1 ? '\u25BC ' : state === 2 ? '\u25B2 ' : '\u21C5 ') + label;
  }
  function applySort(mode) {
    if (!SORTS[mode]) mode = 'title-desc';
    setCookie('rncom_sort', mode);
    var attr = SORTS[mode][0], desc = SORTS[mode][1];
    var rows = Array.prototype.slice.call(tbody.querySelectorAll('tr'));
    rows.sort(function (a, b) {
      var ka, kb;
      if (attr === '__read') {
        ka = a.classList.contains('is-read') ? '1' : '0';
        kb = b.classList.contains('is-read') ? '1' : '0';
      } else {
        ka = a.getAttribute(attr) || ''; kb = b.getAttribute(attr) || '';
      }
      return desc ? (ka < kb ? 1 : ka > kb ? -1 : 0) : (ka < kb ? -1 : ka > kb ? 1 : 0);
    });
    rows.forEach(function (r) { tbody.appendChild(r); });
    paintToggle(mode, 'sortdate', 'title-desc', 'title-asc', 'Diary Date');
    paintToggle(mode, 'sortpub', 'pub-desc', 'pub-asc', 'Posted Date');
    paintToggle(mode, 'sortread', 'read-unread', 'read-read', 'Un/Read');
  }
  var dateBtn = document.getElementById('sortdate');
  if (dateBtn) dateBtn.addEventListener('click', function () {
    var cur = getCookie('rncom_sort');
    applySort(cur === 'title-desc' ? 'title-asc' : 'title-desc');
  });
  var pubBtn = document.getElementById('sortpub');
  if (pubBtn) pubBtn.addEventListener('click', function () {
    var cur = getCookie('rncom_sort');
    applySort(cur === 'pub-desc' ? 'pub-asc' : 'pub-desc');
  });
  var readBtn = document.getElementById('sortread');
  if (readBtn) readBtn.addEventListener('click', function () {
    var cur = getCookie('rncom_sort');
    applySort(cur === 'read-unread' ? 'read-read' : 'read-unread');
  });
  // v03.97: per-reader unread tracking in localStorage (rncom_read = JSON array of storydates)
  var READKEY = 'rncom_read';
  function getRead() { try { return JSON.parse(localStorage.getItem(READKEY) || '[]'); } catch (e) { return []; } }
  function setRead(a) { try { localStorage.setItem(READKEY, JSON.stringify(a)); } catch (e) {} }
  function paintRead() {
    var read = getRead();
    var rows = tbody.querySelectorAll('tr');
    for (var i = 0; i < rows.length; i++) {
      var sd = rows[i].getAttribute('data-story');
      var isRead = read.indexOf(sd) !== -1;
      rows[i].classList.toggle('is-read', isRead);
      var b = rows[i].querySelector('.readbadge');
      if (b) { b.classList.toggle('is-read', isRead); b.textContent = isRead ? 'read' : 'unread'; }
    }
  }
  tbody.addEventListener('click', function (ev) {
    var b = ev.target.closest ? ev.target.closest('.readbadge') : null;
    if (!b) return;
    var sd = b.getAttribute('data-story');
    var read = getRead();
    var ix = read.indexOf(sd);
    if (ix === -1) { read.push(sd); } else { read.splice(ix, 1); }
    setRead(read); paintRead();
    applySort(getCookie('rncom_sort'));
  });
  var markBtns = document.querySelectorAll('[data-mark]');
  for (var i = 0; i < markBtns.length; i++) {
    markBtns[i].addEventListener('click', function () {
      var all = [];
      if (this.getAttribute('data-mark') === 'all-read') {
        var rows = tbody.querySelectorAll('tr');
        for (var j = 0; j < rows.length; j++) all.push(rows[j].getAttribute('data-story'));
      }
      setRead(all); paintRead();
      applySort(getCookie('rncom_sort'));
    });
  }
  var searchInput = document.getElementById('tocsearch');
  var clearSearch = document.getElementById('clearsearch');
  var noResults = document.getElementById('tocnoresults');
  function applyFilter() {
    var query = searchInput ? searchInput.value.trim().toLowerCase() : '';
    var terms = query ? query.split(/\s+/) : [];
    var rows = tbody.querySelectorAll('tr');
    var visible = 0;
    for (var i = 0; i < rows.length; i++) {
      var title = rows[i].querySelector('.col-title');
      var text = (rows[i].getAttribute('data-story') + ' ' + rows[i].getAttribute('data-pub') + ' ' + (title ? title.textContent : '')).toLowerCase();
      var show = true;
      for (var j = 0; j < terms.length; j++) {
        if (text.indexOf(terms[j]) === -1) { show = false; break; }
      }
      rows[i].hidden = !show;
      if (show) visible++;
    }
    if (noResults) noResults.hidden = !query || visible !== 0;
  }
  function resetSearch() {
    if (!searchInput) return;
    searchInput.value = '';
    applyFilter();
    searchInput.focus();
  }
  if (searchInput) {
    searchInput.addEventListener('input', applyFilter);
    searchInput.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && searchInput.value) { ev.preventDefault(); resetSearch(); }
    });
  }
  if (clearSearch) clearSearch.addEventListener('click', resetSearch);
  paintRead();
  applySort(getCookie('rncom_sort'));
  applyFilter();
  var last = getCookie('rncom_last');
  var lr = document.querySelector('.lastread');
  var link = document.getElementById('lastread-link');
  if (last && lr && link) {
    var row = tbody.querySelector('tr[data-story="' + last + '"]');
    if (row) {
      var a = row.querySelector('a');
      if (a) {
        link.href = a.getAttribute('href');
        lr.hidden = false;
      }
    }
  }
})();
</script>
