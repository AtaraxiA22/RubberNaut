---
layout: default
title: "Table of Contents"
permalink: /toc.html
---
<h1>Table of Contents</h1>
<p class="lastread" hidden><a id="lastread-link" href="#">[Open My last Read]</a></p>
<div class="toctable">
<table class="toc" id="toctable">
<thead>
<tr>
  <th class="col-thumb"></th>
  <th class="col-title">Title (begins with story date):<br/>
    <button type="button" class="sortbtn" data-sort="title-desc" title="newest first">&#9660;</button>
    <button type="button" class="sortbtn" data-sort="title-asc" title="oldest first">&#9650;</button>
  </th>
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
  <td class="col-thumb">{% if post.image %}<a href="{{ post.url | relative_url }}" title="Open page"><img class="toc-thumb" src="{{ post.image | relative_url }}" alt="{{ post.title }}"/></a>{% else %}<a href="{{ post.url | relative_url }}" title="Open page"><img class="toc-thumb" src="{{ '/assets/img/toc-placeholder.png' | relative_url }}" alt=""/></a>{% endif %}</td>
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
    'pub-asc': ['data-pub', false]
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
      var ka = a.getAttribute(attr) || '', kb = b.getAttribute(attr) || '';
      return desc ? (ka < kb ? 1 : ka > kb ? -1 : 0) : (ka < kb ? -1 : ka > kb ? 1 : 0);
    });
    rows.forEach(function (r) { tbody.appendChild(r); });
  }
  var btns = document.querySelectorAll('.sortbtn');
  for (var i = 0; i < btns.length; i++) {
    btns[i].addEventListener('click', function () { applySort(this.getAttribute('data-sort')); });
  }
  applySort(getCookie('rncom_sort'));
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
