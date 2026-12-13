(() => {
  'use strict';

  const config = window.NATURAL_SYSTEM_UMAMI;
  if (!config || typeof config !== 'object') return;

  const websiteId = typeof config.websiteId === 'string' ? config.websiteId.trim() : '';
  const scriptSrc = typeof config.scriptSrc === 'string' ? config.scriptSrc.trim() : '';
  if (!/^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$/.test(websiteId)) return;

  let source;
  try {
    source = new URL(scriptSrc);
  } catch (error) {
    return;
  }
  if (source.username || source.password) return;
  if (source.protocol !== 'https:' || !source.pathname.endsWith('.js')) return;

  const script = document.createElement('script');
  script.defer = true;
  script.src = source.href;
  script.setAttribute('data-website-id', websiteId);
  document.head.appendChild(script);
})();
