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
  location.replace(preferredPage.href);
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
    if (!menu.contains(event.target)) menu.open = false;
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

document.querySelectorAll("[data-map]").forEach((map) => {
  map.querySelector(".map-button").addEventListener("click", (event) => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const frame = document.createElement("iframe");
    frame.title = map.dataset.title;
    frame.src = map.dataset.map;
    frame.referrerPolicy = "strict-origin-when-cross-origin";
    frame.allowFullscreen = true;
    event.preventDefault();
    map.replaceChildren(frame);
    frame.focus();
  });
});

const form = document.querySelector("form[data-email]");
if (form) {
  form.querySelector("button[type=submit]").disabled = false;
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = new FormData(form);
    const details = ["name", "email"].map((field) => {
      const label = form.querySelector(`label[for="${field}"]`).textContent;
      return `${label}: ${data.get(field).trim()}`;
    });
    details.push("", data.get("message").trim());
    const subject = encodeURIComponent(form.dataset.subject);
    const body = encodeURIComponent(details.join("\r\n"));
    form.querySelector("[role=status]").textContent = form.dataset.success;
    location.href = `mailto:${form.dataset.email}?subject=${subject}&body=${body}`;
  });
}

document.querySelector("[data-year]").textContent = new Date().getFullYear();
