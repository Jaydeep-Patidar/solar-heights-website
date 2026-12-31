document.addEventListener("DOMContentLoaded", () => {
  const nav = document.querySelector(".site-navbar");
  const mainNav = document.getElementById("mainNav");
  const toggler = document.querySelector(".navbar-toggler");
  const backdrop = document.getElementById("navPopupBackdrop");

  // Sticky navbar scroll class (ignore updates while background is scroll-locked)
  let scrollLocked = false;
  let savedScrollY = 0;
  let prevBodyStyles = null;
  let prevHtmlOverscroll = "";

  const onWindowScroll = () => {
    if (nav && !scrollLocked) {
      nav.classList.toggle("scrolled", window.scrollY > 20);
    }
  };
  if (nav) {
    window.addEventListener("scroll", onWindowScroll, { passive: true });
    onWindowScroll();
  }

  function lockBodyScroll() {
    if (scrollLocked) return;
    scrollLocked = true;
    savedScrollY = window.scrollY || window.pageYOffset || document.documentElement.scrollTop || 0;
    const scrollbarW = window.innerWidth - document.documentElement.clientWidth;

    prevBodyStyles = {
      position: document.body.style.position,
      top: document.body.style.top,
      left: document.body.style.left,
      right: document.body.style.right,
      width: document.body.style.width,
      overflow: document.body.style.overflow,
      paddingRight: document.body.style.paddingRight,
    };
    prevHtmlOverscroll = document.documentElement.style.overscrollBehavior;

    document.documentElement.style.overscrollBehavior = "none";
    document.body.classList.add("popup-scroll-locked");
    document.body.style.position = "fixed";
    document.body.style.top = `-${savedScrollY}px`;
    document.body.style.left = "0";
    document.body.style.right = "0";
    document.body.style.width = "100%";
    document.body.style.overflow = "hidden";
    if (scrollbarW > 0) {
      document.body.style.paddingRight = `${scrollbarW}px`;
    }
  }

  function unlockBodyScroll() {
    if (!scrollLocked) return;
    scrollLocked = false;

    document.body.classList.remove("popup-scroll-locked");
    if (prevBodyStyles) {
      document.body.style.position = prevBodyStyles.position;
      document.body.style.top = prevBodyStyles.top;
      document.body.style.left = prevBodyStyles.left;
      document.body.style.right = prevBodyStyles.right;
      document.body.style.width = prevBodyStyles.width;
      document.body.style.overflow = prevBodyStyles.overflow;
      document.body.style.paddingRight = prevBodyStyles.paddingRight;
      prevBodyStyles = null;
    }
    document.documentElement.style.overscrollBehavior = prevHtmlOverscroll;

    try {
      window.scrollTo({ top: savedScrollY, behavior: "instant" });
    } catch (_) {
      window.scrollTo(0, savedScrollY);
    }
  }

  function isMobileMenuViewport() {
    return window.matchMedia("(max-width: 1199.98px)").matches;
  }

  function updatePopupMaxHeight() {
    if (!mainNav || !nav || !isMobileMenuViewport()) return;
    const headerBar = nav.querySelector(".navbar-brand")?.closest(".container") || nav;
    const barBottom = Math.max(0, Math.min(window.innerHeight * 0.4, headerBar.getBoundingClientRect().top + 82));
    const available = Math.max(180, Math.floor(window.innerHeight - barBottom - 16));
    mainNav.style.maxHeight = `${available}px`;
  }

  function closePopupMenu(returnFocus = false) {
    if (!mainNav || !window.bootstrap) return;
    const instance = window.bootstrap.Collapse.getOrCreateInstance(mainNav, { toggle: false });
    instance.hide();
    if (returnFocus && toggler) {
      toggler.focus();
    }
  }

  const onEscapeKey = (e) => {
    if (e.key === "Escape" && mainNav && mainNav.classList.contains("show")) {
      closePopupMenu(true);
    }
  };

  const onBackdropClick = () => closePopupMenu(false);

  const onResize = () => {
    if (!mainNav) return;
    if (!isMobileMenuViewport()) {
      mainNav.style.maxHeight = "";
      if (scrollLocked) {
        if (backdrop) backdrop.classList.remove("show");
        document.removeEventListener("keydown", onEscapeKey);
        unlockBodyScroll();
        if (window.bootstrap) {
          window.bootstrap.Collapse.getOrCreateInstance(mainNav, { toggle: false }).hide();
        }
      }
    } else if (mainNav.classList.contains("show")) {
      updatePopupMaxHeight();
    }
  };

  if (mainNav) {
    mainNav.addEventListener("show.bs.collapse", () => {
      if (!isMobileMenuViewport()) return;
      lockBodyScroll();
      updatePopupMaxHeight();
      if (backdrop) backdrop.classList.add("show");
      document.addEventListener("keydown", onEscapeKey);
    });

    mainNav.addEventListener("shown.bs.collapse", () => {
      if (isMobileMenuViewport()) {
        updatePopupMaxHeight();
      }
    });

    mainNav.addEventListener("hidden.bs.collapse", () => {
      mainNav.style.maxHeight = "";
      if (backdrop) backdrop.classList.remove("show");
      document.removeEventListener("keydown", onEscapeKey);
      unlockBodyScroll();
    });

    // Prevent wheel/touch scroll chaining past popup top/bottom bounds
    mainNav.addEventListener(
      "wheel",
      (e) => {
        if (!scrollLocked || !isMobileMenuViewport()) return;
        const canScroll = mainNav.scrollHeight > mainNav.clientHeight;
        if (!canScroll) {
          e.preventDefault();
          return;
        }
        const atTop = mainNav.scrollTop <= 0 && e.deltaY < 0;
        const atBottom =
          mainNav.scrollTop + mainNav.clientHeight >= mainNav.scrollHeight - 1 && e.deltaY > 0;
        if (atTop || atBottom) {
          e.preventDefault();
        }
      },
      { passive: false }
    );

    if (backdrop) {
      backdrop.addEventListener("click", onBackdropClick);
    }
    window.addEventListener("resize", onResize, { passive: true });
  }

  // Ensure active link state stays strictly synchronized with current URL path on client too
  if (mainNav) {
    const currentPath = window.location.pathname;
    const links = mainNav.querySelectorAll("a.nav-link");
    const serverMarkedActive = Array.from(links).some((a) => a.classList.contains("active"));
    if (!serverMarkedActive) {
      links.forEach((a) => {
        const href = a.getAttribute("href") || "";
        if (href === "/") {
          if (currentPath === "/") {
            a.classList.add("active");
            a.setAttribute("aria-current", "page");
          }
        } else if (href && currentPath.startsWith(href)) {
          a.classList.add("active");
          a.setAttribute("aria-current", "page");
        }
      });
    }
  }

  // Subtle scroll reveal
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && reveals.length) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add("visible");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.08 }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("visible"));
  }
});
