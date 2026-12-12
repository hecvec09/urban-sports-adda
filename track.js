// Click tracking for service pages (GA4 events)
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a'); if (!a) return;
  var h = a.getAttribute('href') || '', n = null;
  if (h.indexOf('tel:') === 0) n = 'click_call';
  else if (h.indexOf('wa.me') > -1) n = 'click_whatsapp';
  else if (h.indexOf('maps.google') > -1) n = 'click_directions';
  if (!n) return;
  var p = { link_url: h, page: location.pathname };
  if (typeof window.gtag === 'function') window.gtag('event', n, p);
  if (n === 'click_whatsapp') { if (typeof window.gtag === 'function') window.gtag('event', 'generate_lead', { method: 'whatsapp', page: location.pathname }); }
});
