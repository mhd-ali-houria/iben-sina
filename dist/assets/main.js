const preferenceKey = "iben-sena-language";

function readLanguage() {
  try {
    return localStorage.getItem(preferenceKey);
  } catch {
    return null;
  }
}

document.querySelectorAll("[data-language]").forEach((link) => {
  link.addEventListener("click", () => {
    link.search = location.search;
    link.hash = location.hash;
    try {
      localStorage.setItem(preferenceKey, link.dataset.language);
    } catch {
      // Navigation still works when browser storage is disabled.
    }
  });
});

const savedLanguage = readLanguage();
if (
  document.documentElement.hasAttribute("data-default-home") &&
  (savedLanguage === "ar" || savedLanguage === "de") &&
  !location.hash
) {
  const preferredPage = document.querySelector(`[data-language="${savedLanguage}"]`);
  preferredPage.search = location.search;
  location.replace(preferredPage.href);
}

const leadCard = document.querySelector(".lead-card");
if (leadCard) {
  leadCard.querySelector("iframe").title = leadCard.dataset.frameTitle;
}

if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(({ target, isIntersecting }) => {
      if (!isIntersecting) return;
      target.animate(
        [{ opacity: 0.45, transform: "translateY(10px)" }, { opacity: 1, transform: "translateY(0)" }],
        { duration: 650, easing: "ease-out" },
      );
      observer.unobserve(target);
    });
  }, { threshold: 0.15 });

  document.querySelectorAll("[data-reveal]").forEach((element) => observer.observe(element));
}

const menus = [...document.querySelectorAll(".language, .mobile-menu")];
menus.forEach((menu) => {
  menu.addEventListener("toggle", () => {
    if (menu.open) {
      menus.filter((other) => other !== menu).forEach((other) => {
        other.open = false;
      });
    }
  });
});
document.addEventListener("click", (event) => {
  menus.forEach((menu) => {
    if (!menu.contains(event.target) || event.target.closest("a")) menu.open = false;
  });
});
document.addEventListener("keydown", (event) => {
  if (event.key !== "Escape") return;
  const openMenu = menus.find((menu) => menu.open);
  if (openMenu) {
    openMenu.open = false;
    openMenu.querySelector("summary").focus();
  }
});

document.querySelector("[data-year]").textContent = new Date().getFullYear();
