document.querySelectorAll('[data-guard]').forEach(function (el) {
  ['contextmenu', 'dragstart', 'copy', 'selectstart'].forEach(function (type) {
    el.addEventListener(type, function (e) { e.preventDefault(); });
  });
});
