(function () {
  function unavailable() {
    var target = document.getElementById('search');
    if (target) {
      target.textContent = 'Search is unavailable right now. Please try again after the next site build, or browse the Table of Contents.';
    }
  }

  function initialize() {
    var target = document.getElementById('search');
    if (!target) {
      return;
    }
    if (typeof window.PagefindUI !== 'function') {
      unavailable();
      return;
    }
    try {
      new window.PagefindUI({
        element: '#search',
        bundlePath: target.getAttribute('data-pagefind-bundle') || '/pagefind/',
        showImages: false,
        showSubResults: false,
        excerptLength: 30,
        pageSize: 10,
        translations: {
          placeholder: 'Search every letter',
          search_label: 'Search every letter in the journal',
          zero_results: 'No letters found for [SEARCH_TERM]'
        }
      });
    } catch (error) {
      unavailable();
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initialize);
  } else {
    initialize();
  }
})();
