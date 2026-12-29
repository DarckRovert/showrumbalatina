export function initScrollspy() {
  const navContainers = Array.from(document.querySelectorAll('.scrollspy-nav'));
  if (!navContainers.length) return;

  const supportsScrollTargetGroup = CSS.supports('scroll-target-group: auto');

  if (supportsScrollTargetGroup) {
    const syncAriaCurrent = () => {
      navContainers.forEach((nav) => {
        const currentLink = nav.querySelector('a:target-current');
        nav.querySelectorAll('a[href^="#"]').forEach((link) => {
          link.setAttribute('aria-current', link === currentLink ? 'true' : 'false');
        });
      });
    };

    syncAriaCurrent();
    document.addEventListener('scrollend', syncAriaCurrent);
    window.addEventListener('hashchange', syncAriaCurrent);
    return;
  }

  // Fallback para navegadores sin scroll-target-group (Firefox / Safari)
  const sections = Array.from(document.querySelectorAll('main section[id]'));
  if (!sections.length) return;

  const setActive = (id) => {
    navContainers.forEach((nav) => {
      if (!nav.querySelector(`a[href="#${id}"]`)) return;
      nav.querySelectorAll('a[href^="#"]').forEach((link) => {
        const isActive = link.getAttribute('href') === `#${id}`;
        link.classList.toggle('target-current', isActive);
        link.setAttribute('aria-current', isActive ? 'true' : 'false');
      });
    });
  };

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const id = entry.target.getAttribute('id');
          if (id) setActive(id);
        }
      });
    },
    { rootMargin: '-45% 0px -45% 0px', threshold: 0 }
  );

  sections.forEach((section) => observer.observe(section));
}
