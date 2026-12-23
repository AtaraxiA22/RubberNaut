---
layout: default
title: "Table of Contents"
permalink: /toc.html
---
<h1>Table of Contents</h1>
<p class="tocbar"><span class="lastread" hidden><a id="lastread-link" class="sortbtn markall" href="" title="Jump to the date you were last reading">Last Read</a></span> <button type="button" class="sortbtn markall" data-mark="all-read" title="Mark every entry read">Mark all read</button> <button type="button" class="sortbtn markall" data-mark="all-unread" title="Mark every entry unread">Mark all unread</button> <span class="tocbar-hint">(click badge to toggle)</span></p>
<div class="toctable">
<table class="toc" id="toctable">
<thead>
<tr>
  <th class="col-thumb"></th>
  <th class="col-title"><button type="button" class="readsort" id="sortdate" data-sort="title-desc" title="Sort by story date - tap to flip direction">&#8693; Date</button> <span class="sort-hint">&lt;-- toggle sorting --&gt;</span> <button type="button" class="readsort" id="sortread" data-sort="read-unread" title="Sort by read/unread - unread first, tap again to flip">&#8693; Un/Read</button></th>
  <th class="col-pub">PostDate:<br/>
    <button type="button" class="sortbtn" data-sort="pub-desc" title="newest first">&#9660;</button>
    <button type="button" class="sortbtn" data-sort="pub-asc" title="oldest first">&#9650;</button>
  </th>
</tr>
</thead>
<tbody id="tocbody">
{% assign posts = site.journal | sort: "storydate" %}
{% for post in posts %}
<tr data-story="{{ post.storydate }}" data-pub="{{ post.postdate }}">
  <td class="col-thumb"><div class="thumbwrap">{% if post.image %}<a href="{{ post.url | relative_url }}" title="Open page"><img class="toc-thumb" src="{{ post.image | relative_url }}" alt="{{ post.title }}"/></a>{% else %}<a href="{{ post.url | relative_url }}" title="Open page"><img class="toc-thumb" src="{{ '/assets/img/toc-placeholder.png' | relative_url }}" alt=""/></a>{% endif %}<button type="button" class="readbadge" data-story="{{ post.storydate }}" title="Click to toggle read/unread">unread</button></div></td>
  <td class="col-title"><a href="{{ post.url | relative_url }}">{{ post.storydate }} - {{ post.title }}</a>{% if post.teaser %}<div class="teaser" title="{{ post.teaser | escape }}">{{ post.teaser }}</div>{% endif %}</td>
  <td class="col-pub">{{ post.postdate }}</td>
</tr>
{% endfor %}
</tbody>
</table>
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
  function applySort(mode) {
    if (!SORTS[mode]) mode = 'title-desc';
    setCookie('rncom_sort', mode);
    var btns = document.querySelectorAll('.sortbtn');
    for (var i = 0; i < btns.length; i++) {
      btns[i].classList.toggle('active', btns[i].getAttribute('data-sort') === mode);
    }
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
    var rb = document.getElementById('sortread');
    if (rb) {
      var isRead = (mode === 'read-unread' || mode === 'read-read');
      rb.classList.toggle('active', isRead);
      rb.textContent = isRead ? (mode === 'read-unread' ? '\u21C5 Un/Read: unread first' : '\u21C5 Un/Read: read first') : '\u21C5 Un/Read';
    }
    /* v03.134: the Date sort toggle lives in the title header, same boxed look as Un/Read */
    var db = document.getElementById('sortdate');
    if (db) {
      var isDate = (mode === 'title-desc' || mode === 'title-asc');
      db.classList.toggle('active', isDate);
      db.textContent = isDate ? (mode === 'title-desc' ? '\u25BC Date' : '\u25B2 Date') : '\u21C5 Date';
    }
  }
  var btns = document.querySelectorAll('.sortbtn');
  for (var i = 0; i < btns.length; i++) {
    btns[i].addEventListener('click', function () { applySort(this.getAttribute('data-sort')); });
  }
  /* v03.104: read/unread sort toggle - unread first, tap again to flip */
  var readBtn = document.getElementById('sortread');
  if (readBtn) readBtn.addEventListener('click', function () {
    var cur = getCookie('rncom_sort');
    applySort(cur === 'read-unread' ? 'read-read' : 'read-unread');
  });
  /* v03.134: date sort toggle (title header) - newest first by default, tap to flip to oldest first */
  var dateBtn = document.getElementById('sortdate');
  if (dateBtn) dateBtn.addEventListener('click', function () {
    var cur = getCookie('rncom_sort');
    applySort(cur === 'title-desc' ? 'title-asc' : 'title-desc');
  });
  applySort(getCookie('rncom_sort'));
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
    applySort(getCookie('rncom_sort'));  // v03.104: keep a read-sort live while toggling badges
  });
  var markBtns = document.querySelectorAll('.markall');
  for (var i = 0; i < markBtns.length; i++) {
    markBtns[i].addEventListener('click', function () {
      var all = [];
      if (this.getAttribute('data-mark') === 'all-read') {
        var rows = tbody.querySelectorAll('tr');
        for (var j = 0; j < rows.length; j++) all.push(rows[j].getAttribute('data-story'));
      }
      setRead(all); paintRead();
      applySort(getCookie('rncom_sort'));  // v03.104: re-apply after mark-all
    });
  }
  paintRead();
  applySort(getCookie('rncom_sort'));  // v03.104: paint badges BEFORE the initial sort so read-sort sees them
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
