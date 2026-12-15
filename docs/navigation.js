// Follow the actual visit order, including the location, floor or photo in the URL.
(() => {
  const link = document.querySelector('.back-link');
  const root = new URL('./', document.currentScript.src);
  link.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const nav = window.navigation;
    const index = nav?.currentEntry?.index;
    const previous = index > 0 ? nav.entries()[index - 1]?.url : document.referrer;
    // Browser history length alone can include a new tab's blank page.
    const canGoBack = nav?.canGoBack ?? (history.length > 1);
    const localFile = !previous && location.protocol === 'file:';
    if (canGoBack && (localFile || previous?.startsWith(root.href))) {
      event.preventDefault();
      history.back();
      return;
    }

    // A direct visit has no parent page. Prefer the current location on the map.
    const point = document.querySelector('a#back, a#map');
    if (point?.href) link.href = point.href;
  });
})();
