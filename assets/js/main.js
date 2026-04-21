// Mobile nav toggle + current-page highlighting
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var mobile = document.querySelector('.nav-mobile');
  if (toggle && mobile) {
    toggle.addEventListener('click', function () {
      var open = mobile.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // mark current page link in both desktop and mobile nav
  var path = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-list a, .nav-mobile a').forEach(function (a) {
    var href = a.getAttribute('href');
    if (!href) return;
    var last = href.split('/').pop();
    if (last === path) a.classList.add('is-current');
  });
})();
