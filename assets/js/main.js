// Subra Travels — Interactive Controls (ZoomSlider, Header Search, Mobile Drawer, Carousel, Contact Form)
document.addEventListener("DOMContentLoaded", () => {
  // 1. Sticky Navbar scroll state & Go-Top visibility
  const navbar = document.querySelector(".lte-navbar");
  const goTop = document.getElementById("lte-go-top");

  const handleScroll = () => {
    const y = window.scrollY || window.pageYOffset;
    if (navbar) navbar.classList.toggle("scrolled", y > 40);
    if (goTop) goTop.classList.toggle("visible", y > 360);
  };
  window.addEventListener("scroll", handleScroll, { passive: true });
  handleScroll();

  if (goTop) {
    goTop.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  // 2. Mobile Slide-Out Drawer
  const hamburger = document.getElementById("lte-hamburger");
  const drawer = document.getElementById("lte-mobile-drawer");
  const drawerClose = document.getElementById("lte-drawer-close");

  if (hamburger && drawer) {
    hamburger.addEventListener("click", () => {
      drawer.classList.add("open");
      document.body.style.overflow = "hidden";
    });
  }
  const closeDrawer = () => {
    if (drawer) {
      drawer.classList.remove("open");
      document.body.style.overflow = "";
    }
  };
  if (drawerClose) drawerClose.addEventListener("click", closeDrawer);
  if (drawer) {
    drawer.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", closeDrawer);
    });
  }

  // 3. Inline Header Search Bar
  const searchToggle = document.getElementById("lte-top-search-ico");
  const searchOverlay = document.getElementById("lte-search-overlay");
  const searchClose = document.getElementById("lte-search-close");
  const searchInput = document.getElementById("lte-search-input");
  const searchResults = document.getElementById("lte-search-results");

  if (searchToggle && searchOverlay && searchInput && searchResults) {
    const renderResults = (query) => {
      const items = (window.SUBRA_SITE_DATA && window.SUBRA_SITE_DATA.searchItems) || [];
      const q = query.trim().toLowerCase();
      const matches = q
        ? items.filter((item) => item.title.toLowerCase().includes(q) || item.type.toLowerCase().includes(q))
        : items.slice(0, 8);

      if (!matches.length) {
        searchResults.innerHTML = `<div class="lte-search-result-item">No matching vehicles or packages found. Try "Innova", "Volvo", or "Packages".</div>`;
      } else {
        searchResults.innerHTML = matches
          .slice(0, 10)
          .map(
            (m) => `
            <a class="lte-search-result-item" href="${m.url}">
              <span>${m.title}</span>
              <span class="lte-search-result-type">${m.type}</span>
            </a>`
          )
          .join("");
      }
      searchResults.classList.add("open");
    };

    searchToggle.addEventListener("click", () => {
      searchOverlay.classList.add("open");
      searchInput.focus();
      renderResults(searchInput.value);
    });

    if (searchClose) {
      searchClose.addEventListener("click", () => {
        searchOverlay.classList.remove("open");
        searchResults.classList.remove("open");
      });
    }

    searchInput.addEventListener("input", () => renderResults(searchInput.value));

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        searchOverlay.classList.remove("open");
        searchResults.classList.remove("open");
        closeDrawer();
      }
    });
  }

  // 4. Homepage Hero Zoom Slider
  const slides = document.querySelectorAll(".lte-hero-slide");
  const dots = document.querySelectorAll(".lte-hero-dot");
  if (slides.length > 0) {
    let activeIdx = 0;
    let timer = null;

    const showSlide = (idx) => {
      activeIdx = (idx + slides.length) % slides.length;
      slides.forEach((s, i) => s.classList.toggle("active", i === activeIdx));
      dots.forEach((d, i) => d.classList.toggle("active", i === activeIdx));
    };

    const startAuto = () => {
      if (timer) clearInterval(timer);
      timer = setInterval(() => showSlide(activeIdx + 1), 6500);
    };

    dots.forEach((dot, idx) => {
      dot.addEventListener("click", () => {
        showSlide(idx);
        startAuto();
      });
    });

    showSlide(0);
    startAuto();
  }

  // 5. Vehicle Detail Carousel
  const carousel = document.querySelector(".lte-vehicle-carousel");
  if (carousel) {
    const track = carousel.querySelector(".lte-carousel-track");
    const cSlides = carousel.querySelectorAll(".lte-carousel-slide");
    const cDots = carousel.querySelectorAll(".lte-carousel-dot");
    const prevBtn = carousel.querySelector(".lte-carousel-arrow.prev");
    const nextBtn = carousel.querySelector(".lte-carousel-arrow.next");
    let cIdx = 0;

    const updateCarousel = (idx) => {
      cIdx = (idx + cSlides.length) % cSlides.length;
      track.style.transform = `translateX(-${cIdx * 100}%)`;
      cDots.forEach((d, i) => d.classList.toggle("active", i === cIdx));
    };

    if (prevBtn) prevBtn.addEventListener("click", () => updateCarousel(cIdx - 1));
    if (nextBtn) nextBtn.addEventListener("click", () => updateCarousel(cIdx + 1));
    cDots.forEach((d, i) => d.addEventListener("click", () => updateCarousel(i)));
  }

  // 6. Contact / Enquiry Form Handler (with optional WhatsApp instant launch)
  const contactForm = document.getElementById("subra-contact-form");
  const formStatus = document.getElementById("subra-form-status");
  if (contactForm && formStatus) {
    contactForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const name = (contactForm.querySelector('[name="field-name"]')?.value || "").trim();
      const email = (contactForm.querySelector('[name="field-email"]')?.value || "").trim();
      const phone = (contactForm.querySelector('[name="field-phone"]')?.value || "").trim();
      const msg = (contactForm.querySelector('[name="field-message"]')?.value || "").trim();

      const summary = `Hello Subra Travels, I am ${name || "a customer"} (${phone || email}). Enquiry: ${msg || "Car rental quote"}`;
      const waUrl = `https://api.whatsapp.com/send?phone=919176604555&text=${encodeURIComponent(summary)}`;

      formStatus.innerHTML = `Thank you${name ? ", " + name : ""}! Your enquiry is ready. Our West Tambaram desk is open 24 hours on <strong>+91 91766 04555</strong> — <a href="${waUrl}" target="_blank" rel="noopener" style="text-decoration:underline;color:#156c35;">click here to send immediately via WhatsApp</a>.`;
      formStatus.classList.add("show");
      contactForm.reset();
    });
  }
});
