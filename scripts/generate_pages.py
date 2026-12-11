import html
import os

ROOT = r"c:\Projects\subra-travels"

BUSINESS = {
    "name": "Subra Travels",
    "tagline": "Travel Agency in Tamil Nadu",
    "address": "Old Perungalathur No.1, Perumal Street, Near Annai Arul Hospital, West Tambaram, Chennai, Tamil Nadu 600063",
    "phone_display": "+91 91766 04555",
    "phone_raw": "091766 04555",
    "phone_href": "tel:+919176604555",
    "whatsapp_href": "https://api.whatsapp.com/send?phone=919176604555&text=Hello%20Subra%20Travels,%20I%27m%20interested%20in%20booking%20a%20cab.%20Could%20you%20please%20assist%20me",
    "hours": "Open 24 Hours",
    "google_rating": "4.2",
    "google_reviews_count": "55 Google reviews",
    "google_url": "https://www.google.com/search?q=subra+travels+tambaram",
    "justdial_rating": "4.2/5",
    "justdial_votes": "Justdial · 118 votes",
    "justdial_url": "https://www.justdial.com/Chennai/Subra-Travels-Near-Annai-Arul-Hospital-Tambaram-West/044PXX44-XX44-140227152700-Z1P3_BZDET",
    "maps_embed": "https://maps.google.com/maps?q=Subra+Travels,+Old+Perungalathur,+West+Tambaram,+Chennai,+Tamil+Nadu+600063&t=&z=15&ie=UTF8&iwloc=&output=embed",
    "maps_link": "https://www.google.com/maps/search/?api=1&query=Subra+Travels+Old+Perungalathur+No.1+Perumal+Street+West+Tambaram+Chennai+600063",
}

NAV_ITEMS = [
    ("Home", "index.html", True),
    ("About us", "about.html", True),
    ("Tariff", "car-rental.html", True),
    ("Packages", "packages.html", True),
    ("Contact", "contact.html", False),
]

CATEGORIES = [
    ("Luxury Car Rental", "luxury-car-rental-in-chennai.html"),
    ("Volvo Bus Rental", "volvo-bus-rental-in-chennai.html"),
    ("Mini Bus Rental", "mini-bus-rental-in-chennai.html"),
    ("Innova Car Rental", "innova-car-rental-in-chennai.html"),
    ("Tempo Traveller Rental", "tempo-traveller-rental-in-chennai.html"),
    ("Kerala Boating Service", "kerala-boating-service-alleppey.html"),
]

FLEETS = [
    {
        "slug": "swift-dzire-car-rental-in-chennai.html",
        "name": "SWIFT DZIRE",
        "image": "assets/images/fleet-swift-dzire.png",
        "gallery": ["assets/images/fleet-swift-dzire.png", "assets/images/fleet-toyota-etios.png", "assets/images/showcase-car.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 1300"),
            ("10 Hour and 100 Kms", "Rs 2600"),
            ("Extra Hours", "Rs 260"),
            ("Extra kms", "Rs 14"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 14 · Driver Bata Rs 600/day",
        "seats": "4 + 1 Chauffeur",
        "desc": "Compact, fuel-efficient sedan ideal for Chennai airport transfers, Tambaram city commutes, and budget-friendly outstation family trips.",
    },
    {
        "slug": "toyota-etios-car-rental-in-chennai.html",
        "name": "TOYOTA ETIOS",
        "image": "assets/images/fleet-toyota-etios.png",
        "gallery": ["assets/images/fleet-toyota-etios.png", "assets/images/fleet-swift-dzire.png", "assets/images/showcase-car.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 1400"),
            ("10 Hour and 100 Kms", "Rs 2800"),
            ("Extra Hours", "Rs 280"),
            ("Extra kms", "Rs 15"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 15 · Driver Bata Rs 600/day",
        "seats": "4 + 1 Chauffeur",
        "desc": "Spacious cabin and generous boot luggage capacity, trusted by corporate guests and daily business travelers across Chennai & Tamil Nadu.",
    },
    {
        "slug": "toyota-innova-car-rental-in-chennai.html",
        "name": "TOYOTA INNOVA",
        "image": "assets/images/fleet-toyota-innova.png",
        "gallery": ["assets/images/fleet-toyota-innova.png", "assets/images/fleet-toyota-innova-crysta.png", "assets/images/showcase-car.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 1800"),
            ("10 Hour and 100 Kms", "Rs 3600"),
            ("Extra Hours", "Rs 360"),
            ("Extra kms", "Rs 18"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 18 · Driver Bata Rs 600/day",
        "seats": "7 + 1 Chauffeur",
        "desc": "India's most dependable family and corporate MPV with smooth highway suspension for temple tours, Tirupati, Pondicherry, and airport pickups.",
    },
    {
        "slug": "toyota-innova-crysta-car-rental-in-chennai.html",
        "name": "TOYOTA INNOVA CRYSTA",
        "image": "assets/images/fleet-toyota-innova-crysta.png",
        "gallery": ["assets/images/fleet-toyota-innova-crysta.png", "assets/images/fleet-toyota-innova.png", "assets/images/showcase-car.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 2200"),
            ("10 Hour and 100 Kms", "Rs 4400"),
            ("Extra Hours", "Rs 420"),
            ("Extra kms", "Rs 22"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 22 · Driver Bata Rs 650/day",
        "seats": "7 + 1 Chauffeur",
        "desc": "Executive captain seats, dual-zone AC, and refined ride comfort tailored for VIP airport transfers and long Tamil Nadu outstation journeys.",
    },
    {
        "slug": "honda-city-car-rental-in-chennai.html",
        "name": "HONDA CITY",
        "image": "assets/images/fleet-honda-city.png",
        "gallery": ["assets/images/fleet-honda-city.png", "assets/images/fleet-corolla-altis.png", "assets/images/showcase-car.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 2400"),
            ("10 Hour and 100 Kms", "Rs 4800"),
            ("Extra Hours", "Rs 440"),
            ("Extra kms", "Rs 22"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 22 · Driver Bata Rs 650/day",
        "seats": "4 + 1 Chauffeur",
        "desc": "Refined executive sedan offering plush rear legroom and whisper-quiet cabin comfort for client meetings and city hospitality.",
    },
    {
        "slug": "toyota-corolla-altis-car-rental-in-chennai.html",
        "name": "TOYOTA COROLLA ALTIS",
        "image": "assets/images/fleet-corolla-altis.png",
        "gallery": ["assets/images/fleet-corolla-altis.png", "assets/images/fleet-honda-city.png", "assets/images/showcase-car.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 2800"),
            ("10 Hour and 100 Kms", "Rs 5600"),
            ("Extra Hours", "Rs 540"),
            ("Extra kms", "Rs 25"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 25 · Driver Bata Rs 700/day",
        "seats": "4 + 1 Chauffeur",
        "desc": "Premium D-segment executive sedan favored by senior leadership, diplomatic guests, and corporate roadshows in Chennai.",
    },
    {
        "slug": "mercedes-benz-e-class-car-rental-in-chennai.html",
        "name": "MERCEDES BENZ E CLASS",
        "image": "assets/images/fleet-benz-e-class.png",
        "gallery": ["assets/images/fleet-benz-e-class.png", "assets/images/fleet-benz-s-class.png", "assets/images/hero-bridal.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 7000"),
            ("10 Hour and 100 Kms", "Rs 14000"),
            ("Extra Hours", "Rs 1500"),
            ("Extra kms", "Rs 175"),
        ],
        "outstation": "Minimum 200 kms/day · Extra Km Rs 125 · Driver Bata Rs 700/day",
        "seats": "4 + 1 Chauffeur",
        "desc": "Signature executive luxury sedan for C-suite travel, VIP receptions, and special wedding arrivals across Chennai.",
    },
    {
        "slug": "mercedes-benz-s-car-class-rental-in-chennai.html",
        "name": "MERCEDES BENZ S CLASS",
        "image": "assets/images/fleet-benz-s-class.png",
        "gallery": ["assets/images/fleet-benz-s-class.png", "assets/images/fleet-benz-e-class.png", "assets/images/hero-bridal.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 12500"),
            ("10 Hour and 100 Kms", "Rs 25000"),
            ("Extra Hours", "Rs 2000"),
            ("Extra kms", "Rs 150"),
        ],
        "outstation": "Minimum 200 kms/day · Extra Km Rs 150 · Driver Bata Rs 800/day",
        "seats": "4 + 1 Chauffeur",
        "desc": "Flagship luxury limousine experience with reclining lounge seating and uniformed chauffeur service for ultra-VIP occasions.",
    },
    {
        "slug": "toyota-fortuner-car-rental-in-chennai.html",
        "name": "TOYOTA FORTUNER",
        "image": "assets/images/fleet-toyota-fortuner.png",
        "gallery": ["assets/images/fleet-toyota-fortuner.png", "assets/images/fleet-innova-hycross.png", "assets/images/showcase-car.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 4500"),
            ("10 Hour and 100 Kms", "Rs 9000"),
            ("Extra Hours", "Rs 600"),
            ("Extra kms", "Rs 65"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 65 · Driver Bata Rs 700/day",
        "seats": "7 + 1 Chauffeur",
        "desc": "Commanding full-size SUV combining rugged road presence with executive comfort for VIP tours and hill-station drives.",
    },
    {
        "slug": "kia-carnival-car-rental-in-chennai.html",
        "name": "KIA CARNIVAL",
        "image": "assets/images/fleet-kia-carnival.png",
        "gallery": ["assets/images/fleet-kia-carnival.png", "assets/images/fleet-toyota-innova-crysta.png", "assets/images/showcase-car.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 2500"),
            ("10 Hour and 100 Kms", "Rs 5000"),
            ("Extra Hours", "Rs 500"),
            ("Extra kms", "Rs 40"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 40 · Driver Bata Rs 700/day",
        "seats": "7 + 1 Chauffeur",
        "desc": "Limousine-grade luxury MPV with generous cabin space, dual sunroof, and smooth family travel ergonomics.",
    },
    {
        "slug": "innova-hycross-car-rental-in-chennai.html",
        "name": "INNOVA HYCROSS",
        "image": "assets/images/fleet-innova-hycross.png",
        "gallery": ["assets/images/fleet-innova-hycross.png", "assets/images/fleet-toyota-innova-crysta.png", "assets/images/showcase-car.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 2500"),
            ("10 Hour and 100 Kms", "Rs 5000"),
            ("Extra Hours", "Rs 500"),
            ("Extra kms", "Rs 40"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 40 · Driver Bata Rs 700/day",
        "seats": "7 + 1 Chauffeur",
        "desc": "Next-generation Toyota hybrid MPV offering quiet, plush monocoque ride quality for airport, corporate, and family bookings.",
    },
    {
        "slug": "force-urbania-12-seater-rental-in-chennai.html",
        "name": "FORCE URBANIA",
        "image": "assets/images/fleet-force-urbania.png",
        "gallery": ["assets/images/fleet-force-urbania.png", "assets/images/fleet-tempo-12.png", "assets/images/service-employee.jpg"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 3000"),
            ("10 Hour and 100 Kms", "Rs 6000"),
            ("Extra Hours", "Rs 500"),
            ("Extra kms", "Rs 40"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 40 · Driver Bata Rs 700/day",
        "seats": "12 + 1 Chauffeur",
        "desc": "Modern European-styled 12-seater luxury van with individual AC vents, reclining seats, and panoramic windows for executive groups.",
    },
    {
        "slug": "12-seater-tempo-traveller-rental-in-chennai.html",
        "name": "TEMPO TRAVELLER 12 SEATER (LUXURY)",
        "image": "assets/images/fleet-tempo-12.png",
        "gallery": ["assets/images/fleet-tempo-12.png", "assets/images/fleet-tempo-18.png"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 2500"),
            ("10 Hour and 100 Kms", "Rs 5000"),
            ("Extra Hours", "Rs 500"),
            ("Extra kms", "Rs 22"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 22 · Driver Bata Rs 650/day",
        "seats": "12 + 1 Chauffeur",
        "desc": "Air-conditioned 12-seater pushback tempo traveller for family pilgrimages, Kanchipuram-Mahabalipuram tours, and corporate outings.",
    },
    {
        "slug": "18-seater-tempo-traveller-rental-in-chennai.html",
        "name": "TEMPO TRAVELLER 18 SEATER (LUXURY)",
        "image": "assets/images/fleet-tempo-18.png",
        "gallery": ["assets/images/fleet-tempo-18.png", "assets/images/fleet-tempo-12.png"],
        "tariffs": [
            ("5 Hour and 50 Kms", "Rs 2750"),
            ("10 Hour and 100 Kms", "Rs 5500"),
            ("Extra Hours", "Rs 550"),
            ("Extra kms", "Rs 26"),
        ],
        "outstation": "Minimum 250 kms/day · Extra Km Rs 26 · Driver Bata Rs 700/day",
        "seats": "18 + 1 Chauffeur",
        "desc": "Spacious 18-seater AC luxury tempo traveller equipped with comfortable pushback seats and ample luggage carrier.",
    },
    {
        "slug": "36-seater-bus-rental-in-chennai.html",
        "name": "LARGE COACH (36 SEATER)",
        "image": "assets/images/fleet-bus-36.png",
        "outdoor": True,
        "gallery": ["assets/images/fleet-bus-36.png", "assets/images/fleet-bus-41.png"],
        "tariffs": [
            ("1 Day in Chennai 150 kms", "Rs 16500"),
            ("1 Day Coverage With 200 kms", "Rs 18500"),
        ],
        "outstation": "Both Interior & Exterior AC · Extra Km Rs 85 · Driver Bata Rs 800/day",
        "seats": "36 + 1 Chauffeur",
        "desc": "Full-size 36-seater luxury coach ideal for wedding guest transfers, college excursions, and corporate offsites across South India.",
    },
    {
        "slug": "40-seater-bus-rental-in-chennai.html",
        "name": "VOLVO LARGE COACH 41 SEATER",
        "image": "assets/images/fleet-bus-41.png",
        "outdoor": True,
        "gallery": ["assets/images/fleet-bus-41.png", "assets/images/fleet-bus-36.png"],
        "tariffs": [
            ("1 Day in Chennai 150 kms", "Rs 20000"),
            ("1 Day Coverage With 200 kms", "Rs 22000"),
        ],
        "outstation": "Both Interior & Exterior AC · Extra Km Rs 100 · Driver Bata Rs 900/day",
        "seats": "41 + 1 Chauffeur",
        "desc": "Flagship air-suspended Volvo 41-seater coach offering smooth, fatigue-free highway travel for large delegations and tour groups.",
    },
]

# SVG icons used consistently
ICONS = {
    "phone": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
    "pin": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "star": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>',
    "clock": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
    "search": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>',
    "whatsapp": '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.816 9.816 0 0 0 12.04 2zm5.81 14.1c-.24.68-1.41 1.31-1.95 1.39-.5.08-1.13.11-1.82-.11-.42-.13-.96-.31-1.66-.61-2.91-1.26-4.81-4.2-4.96-4.4-.14-.2-1.18-1.57-1.18-3 0-1.43.75-2.13 1.02-2.42.26-.29.58-.36.77-.36.19 0 .39 0 .56.01.18.01.42-.07.66.51.24.59.83 2.02.9 2.17.07.14.12.31.02.5-.1.2-.15.31-.29.48-.14.17-.3.38-.43.51-.14.14-.29.3-.12.59.17.29.76 1.25 1.63 2.03 1.12 1 2.07 1.31 2.36 1.46.29.14.46.12.63-.07.17-.2.72-.84.91-1.13.19-.29.38-.24.64-.14.26.1 1.67.79 1.96.93.29.15.48.22.55.34.07.12.07.7-.17 1.38z"/></svg>',
}


def render_header(active_slug: str) -> str:
    nav_links = []
    for label, href, has_child in NAV_ITEMS:
        is_active = (active_slug == href) or (active_slug in [f["slug"] for f in FLEETS] and href == "car-rental.html")
        cls = ' class="active"' if is_active else ""
        chev = '<span class="nav-chevron">&rsaquo;</span>' if has_child else ""
        nav_links.append(f'<li><a href="{href}"{cls}>{label}{chev}</a></li>')

    mobile_links = []
    for label, href, has_child in NAV_ITEMS:
        is_active = (active_slug == href)
        cls = ' class="active"' if is_active else ""
        plus = '<span class="plus-mark">+</span>' if has_child else ""
        mobile_links.append(f'<a href="{href}"{cls}><span>{label}</span>{plus}</a>')

    return f"""
  <div class="lte-header-wrapper">
    <nav class="lte-navbar" aria-label="Main Navigation">
      <div class="container lte-navbar-inner">
        <a class="lte-logo-link" href="index.html" aria-label="Subra Travels Home">
          <span class="subra-logo-badge">
            <img src="assets/images/subra-logo.png" alt="Subra Travels">
          </span>
        </a>

        <ul class="lte-nav-menu" id="menu-main-menu">
          {''.join(nav_links)}
        </ul>

        <div class="lte-header-right">
          <a href="{BUSINESS['phone_href']}" class="lte-phone-cta">
            <span class="lte-phone-circle">{ICONS['phone']}</span>
            <span class="lte-phone-meta">
              <span class="lte-phone-label">Call Now to Reserve a Car</span>
              <span class="lte-phone-number">{BUSINESS['phone_display']}</span>
            </span>
          </a>
          <button type="button" class="lte-search-btn" id="lte-top-search-ico" aria-label="Search vehicles and packages">
            {ICONS['search']}
          </button>
        </div>

        <button type="button" class="lte-hamburger" id="lte-hamburger" aria-label="Open mobile menu">
          <span></span><span></span><span></span>
        </button>

        <div class="lte-search-overlay" id="lte-search-overlay">
          {ICONS['search']}
          <input type="text" id="lte-search-input" placeholder="Search cars, tempo traveller, Volvo bus, packages..." autocomplete="off">
          <button type="button" class="lte-search-close" id="lte-search-close" aria-label="Close search">&times;</button>
          <div class="lte-search-results" id="lte-search-results"></div>
        </div>
      </div>
    </nav>
  </div>

  <div class="lte-mobile-drawer" id="lte-mobile-drawer" aria-hidden="true">
    <div>
      <div class="lte-mobile-drawer-top">
        <a href="index.html" class="lte-logo-link">
          <span class="subra-logo-badge">
            <img src="assets/images/subra-logo.png" alt="Subra Travels">
          </span>
        </a>
        <button type="button" class="lte-drawer-close" id="lte-drawer-close" aria-label="Close menu">&times;</button>
      </div>
      <div class="lte-mobile-nav">
        {''.join(mobile_links)}
      </div>
    </div>
    <div class="lte-mobile-drawer-footer">
      <a href="{BUSINESS['phone_href']}" class="lte-btn">Call {BUSINESS['phone_display']}</a>
      <a href="{BUSINESS['whatsapp_href']}" target="_blank" rel="noopener" class="lte-btn lte-btn-whatsapp">WhatsApp Booking (24 Hours)</a>
      <div class="lte-mobile-socials">
        <a href="{BUSINESS['google_url']}" target="_blank" rel="noopener" aria-label="Google Reviews">G</a>
        <a href="{BUSINESS['justdial_url']}" target="_blank" rel="noopener" aria-label="Justdial">JD</a>
        <a href="{BUSINESS['maps_link']}" target="_blank" rel="noopener" aria-label="Directions">Map</a>
      </div>
    </div>
  </div>
"""


def render_footer() -> str:
    return f"""
  <footer id="lte-widgets-footer">
    <div class="lte-footer-map-watermark" aria-hidden="true">
      <svg width="520" height="320" viewBox="0 0 520 320" fill="none" stroke="white" stroke-width="1.5">
        <path d="M220 20 L260 45 L295 85 L340 105 L360 135 L335 165 L305 215 L265 295 L235 280 L215 220 L185 185 L165 140 L195 95 L185 55 Z" stroke-dasharray="5 5"/>
        <circle cx="268" cy="242" r="6" fill="#4f5dec" stroke="white"/>
      </svg>
    </div>

    <div class="container lte-footer-inner">
      <div class="lte-footer-logo-row">
        <a href="index.html" class="lte-logo-link">
          <span class="subra-logo-badge subra-logo-badge--footer">
            <img src="assets/images/subra-logo.png" alt="Subra Travels">
          </span>
        </a>
      </div>

      <div class="lte-footer-info-grid">
        <div class="lte-footer-col">
          <span class="icon">{ICONS['phone']}</span>
          <h5>Call Us 24/7</h5>
          <p><a href="{BUSINESS['phone_href']}">{BUSINESS['phone_display']}</a></p>
          <p><a href="{BUSINESS['whatsapp_href']}" target="_blank" rel="noopener">WhatsApp Booking</a></p>
        </div>

        <div class="lte-footer-col">
          <span class="icon">{ICONS['pin']}</span>
          <h5>West Tambaram, Chennai</h5>
          <p><a href="{BUSINESS['maps_link']}" target="_blank" rel="noopener">{BUSINESS['address']}</a></p>
        </div>

        <div class="lte-footer-col">
          <span class="icon">{ICONS['star']}</span>
          <h5>Customer Ratings</h5>
          <p><a href="{BUSINESS['google_url']}" target="_blank" rel="noopener">4.2 &#9733; (55 Google Reviews)</a></p>
          <p><a href="{BUSINESS['justdial_url']}" target="_blank" rel="noopener">4.2/5 Justdial &middot; 118 Votes</a></p>
        </div>

        <div class="lte-footer-col">
          <span class="icon">{ICONS['clock']}</span>
          <h5>Working Hours</h5>
          <p><strong>Open 24 Hours</strong></p>
          <p>Mon &ndash; Sun: 24/7 Service</p>
        </div>
      </div>

      <div class="lte-footer-nav">
        <a href="index.html">Home</a>
        <a href="about.html">About Us</a>
        <a href="car-rental.html">Tariff</a>
        <a href="packages.html">Packages</a>
        <a href="contact.html">Contact</a>
        <a href="luxury-car-rental-in-chennai.html">Luxury Cars</a>
        <a href="volvo-bus-rental-in-chennai.html">Volvo Bus</a>
      </div>

      <div class="lte-copyright">
        &copy; All Rights Reserved &ndash; Subra Travels, West Tambaram, Chennai &middot; Travel Agency in Tamil Nadu
      </div>
    </div>
  </footer>

  <a class="lte-float-call" href="{BUSINESS['phone_href']}" aria-label="Call Subra Travels">
    {ICONS['phone']}
  </a>

  <a class="lte-float-whatsapp" href="{BUSINESS['whatsapp_href']}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp with Subra Travels">
    {ICONS['whatsapp']}
  </a>

  <button type="button" class="lte-go-top" id="lte-go-top" aria-label="Scroll to top">go top</button>
"""


def render_shell(title: str, description: str, active_slug: str, body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="icon" type="image/png" href="assets/images/subra-logo.png">
  <link rel="stylesheet" href="assets/css/styles.css">
</head>
<body>
{render_header(active_slug)}
{body_html}
{render_footer()}
  <script src="assets/js/site-data.js"></script>
  <script src="assets/js/main.js"></script>
</body>
</html>
"""


def render_fleet_cards() -> str:
    cards = []
    for v in FLEETS:
        tariff_li = "".join(
            f'<li><span class="check">&#10003;</span><span>{html.escape(k)} <strong>{html.escape(val)}</strong></span></li>'
            for k, val in v["tariffs"]
        )
        photo_cls = "lte-fleet-photo is-outdoor" if v.get("outdoor") else "lte-fleet-photo"
        cards.append(f"""
        <article class="lte-fleet-card">
          <a href="{v['slug']}" class="{photo_cls}">
            <img src="{v['image']}" alt="{html.escape(v['name'])} Rental in Chennai - Subra Travels">
          </a>
          <div class="lte-fleet-body">
            <h3><a href="{v['slug']}">{html.escape(v['name'])}</a></h3>
            <ul class="lte-tariff-list">
              {tariff_li}
            </ul>
          </div>
        </article>""")
    return "\n".join(cards)


def render_reviews_section() -> str:
    return f"""
  <section class="lte-reviews-section" id="happy-clients">
    <div class="container">
      <div class="lte-section-heading">
        <h6>Customer Reviews</h6>
        <h3>Rated 4.2 &#9733; Across Google &amp; Justdial</h3>
        <div class="lte-heading-bar"></div>
      </div>

      <div class="lte-rating-badges">
        <a href="{BUSINESS['google_url']}" target="_blank" rel="noopener" class="lte-rating-pill">
          <span class="lte-rating-score">4.2</span>
          <div>
            <div class="lte-rating-stars">&#9733;&#9733;&#9733;&#9733;&#9734;</div>
            <div class="lte-rating-source">55 Google Reviews &middot; Travel Agency in Tamil Nadu</div>
          </div>
        </a>
        <a href="{BUSINESS['justdial_url']}" target="_blank" rel="noopener" class="lte-rating-pill">
          <span class="lte-rating-score">4.2/5</span>
          <div>
            <div class="lte-rating-stars">&#9733;&#9733;&#9733;&#9733;&#9734;</div>
            <div class="lte-rating-source">Justdial &middot; 118 Votes &middot; West Tambaram</div>
          </div>
        </a>
      </div>

      <div class="lte-reviews-grid">
        <div class="lte-review-card">
          <div class="lte-rating-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
          <p class="lte-review-quote">&ldquo;Super rental cars and good budget deals..&rdquo;</p>
          <div class="lte-review-author">Google Customer Review &middot; Tambaram, Chennai</div>
        </div>
        <div class="lte-review-card">
          <div class="lte-rating-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
          <p class="lte-review-quote">&ldquo;Very good drivers and polite service&rdquo;</p>
          <div class="lte-review-author">Google Customer Review &middot; Verified Trip</div>
        </div>
        <div class="lte-review-card">
          <div class="lte-rating-stars">&#9733;&#9733;&#9733;&#9733;&#9734;</div>
          <p class="lte-review-quote">&ldquo;Open 24 hours near Annai Arul Hospital, West Tambaram &mdash; punctual airport &amp; outstation pickups.&rdquo;</p>
          <div class="lte-review-author">Subra Travels &middot; 24/7 Dispatch</div>
        </div>
      </div>
    </div>
  </section>
"""


def render_partners_strip() -> str:
    partners = ["Maersk Line", "Mahindra Finance", "Sreenivas Housing", "Elecon", "Vamaja", "Chennai Corporate Fleet"]
    items = "".join(
        f'<a href="corporate-car-rental-in-chennai.html" class="lte-partner-item"><span class="lte-partner-badge">{p}</span></a>'
        for p in partners
    )
    return f"""
  <section class="lte-partners" aria-label="Our Corporate Clients">
    <div class="container">
      <div class="lte-partners-grid">
        {items}
      </div>
    </div>
  </section>
"""


def render_categories_sidebar(active_slug: str) -> str:
    links = []
    for label, href in CATEGORIES:
        cls = ' class="active"' if active_slug == href else ""
        links.append(f'<li><a href="{href}"{cls}><span>{label}</span><span>&rsaquo;</span></a></li>')
    return f"""
      <aside class="lte-sidebar">
        <div class="lte-widget">
          <h4>Categories</h4>
          <ul class="lte-sidebar-links">
            {''.join(links)}
          </ul>
        </div>
        <div class="lte-widget">
          <h4>About us</h4>
          <img src="assets/images/slide-1.jpg" alt="Subra Travels Chauffeurs and Fleet" style="width:100%;border-radius:4px;margin-bottom:14px;object-fit:cover;">
          <p style="font-size:14px;margin:0 0 16px;">Subra Travels in West Tambaram, Chennai offers 24-hour car rental, luxury coaches, airport transfers, and Tamil Nadu &amp; Kerala tour packages with polite chauffeurs.</p>
          <a href="about.html" class="lte-btn" style="width:100%;">Read More</a>
        </div>
      </aside>
"""


def render_fleets_sidebar(active_slug: str) -> str:
    links = []
    for f in FLEETS:
        cls = ' class="active"' if active_slug == f["slug"] else ""
        links.append(f'<li><a href="{f["slug"]}"{cls}><span>{html.escape(f["name"])}</span><span>&rsaquo;</span></a></li>')
    return f"""
      <aside class="lte-sidebar">
        <div class="lte-widget">
          <h4>Fleets</h4>
          <ul class="lte-sidebar-links">
            {''.join(links)}
          </ul>
        </div>
        <div class="lte-widget">
          <h4>About us</h4>
          <p style="font-size:14px;margin:0 0 16px;">Open 24 Hours at Old Perungalathur No.1, Perumal Street, Near Annai Arul Hospital, West Tambaram. Call {BUSINESS['phone_display']}.</p>
          <a href="about.html" class="lte-btn" style="width:100%;">Read More</a>
        </div>
      </aside>
"""


def render_inner_banner(title: str, crumb: str, bg_image: str = "assets/images/hero-bus.jpg") -> str:
    return f"""
  <section class="lte-page-header">
    <div class="lte-page-header-bg" style="background-image:url('{bg_image}');"></div>
    <div class="container">
      <h1>{html.escape(title)}</h1>
      <div class="lte-breadcrumb">
        <a href="index.html">Home</a>
        <span>//</span>
        <span>{html.escape(crumb)}</span>
      </div>
    </div>
  </section>
"""


def build_index():
    body = f"""
  <section class="lte-slider-zoom" aria-label="Hero Showcase">
    <div class="lte-hero-slide active">
      <div class="lte-hero-bg" style="background-image:url('assets/images/slide-1.jpg');"></div>
      <div class="lte-hero-overlay"></div>
      <div class="lte-hero-content">
        <h1 class="lte-hero-title"><span class="accent">VIP</span><span class="plain">Transfers</span></h1>
        <p class="lte-hero-subtitle">for your Success in Business</p>
        <div class="lte-hero-meta-pill">
          <span class="stars">&#9733; 4.2 (55 Google Reviews)</span>
          <span>&bull;</span>
          <span>West Tambaram, Chennai</span>
          <span>&bull;</span>
          <span>Open 24 Hours</span>
        </div>
      </div>
    </div>

    <div class="lte-hero-slide">
      <div class="lte-hero-bg" style="background-image:url('assets/images/slide-2.jpg');"></div>
      <div class="lte-hero-overlay"></div>
      <div class="lte-hero-content">
        <h2 class="lte-hero-title"><span class="accent">Travel</span><span class="plain">Well</span></h2>
        <p class="lte-hero-subtitle">we make memories nice and easy</p>
      </div>
    </div>

    <div class="lte-hero-slide">
      <div class="lte-hero-bg" style="background-image:url('assets/images/slide-3.jpg');"></div>
      <div class="lte-hero-overlay"></div>
      <div class="lte-hero-content">
        <h2 class="lte-hero-title"><span class="accent">Enjoy</span><span class="plain">the ride</span></h2>
        <p class="lte-hero-subtitle">the inspiration comes standard</p>
      </div>
    </div>

    <div class="lte-hero-slide">
      <div class="lte-hero-bg" style="background-image:url('assets/images/slide-4.jpg');"></div>
      <div class="lte-hero-overlay"></div>
      <div class="lte-hero-content">
        <h2 class="lte-hero-title"><span class="accent">Design</span><span class="plain">with Technology</span></h2>
        <p class="lte-hero-subtitle">a luxury experience for everyone</p>
      </div>
    </div>

    <div class="lte-hero-dots" aria-label="Slide controls">
      <button type="button" class="lte-hero-dot active" aria-label="Slide 1"></button>
      <button type="button" class="lte-hero-dot" aria-label="Slide 2"></button>
      <button type="button" class="lte-hero-dot" aria-label="Slide 3"></button>
      <button type="button" class="lte-hero-dot" aria-label="Slide 4"></button>
    </div>
  </section>

  <section class="lte-services-sc">
    <div class="container">
      <div class="lte-services-grid">
        <article class="lte-service-card">
          <a href="corporate-car-rental-in-chennai.html" class="lte-service-thumb">
            <img src="assets/images/fleet-benz-e.jpg" alt="Corporate Transport - Subra Travels">
          </a>
          <div class="lte-service-info">
            <h4><a href="corporate-car-rental-in-chennai.html">Corporate Transport <span>&rarr;</span></a></h4>
            <p>Professionally Trained Chauffeurs to Corporate.</p>
          </div>
        </article>

        <article class="lte-service-card">
          <a href="employee-transportation-services-in-chennai.html" class="lte-service-thumb">
            <img src="assets/images/service-employee.jpg" alt="Employee Transport - Subra Travels">
          </a>
          <div class="lte-service-info">
            <h4><a href="employee-transportation-services-in-chennai.html">Employee Transport <span>&rarr;</span></a></h4>
            <p>Commute with comfort and ease: Your ride to work.</p>
          </div>
        </article>

        <article class="lte-service-card">
          <a href="bridal-car-rental-in-chennai.html" class="lte-service-thumb">
            <img src="assets/images/hero-bridal.jpg" alt="Events and Wedding Car Rental - Subra Travels">
          </a>
          <div class="lte-service-info">
            <h4><a href="bridal-car-rental-in-chennai.html">Events &amp; Wedding <span>&rarr;</span></a></h4>
            <p>Luxury wedding car rental in Chennai? Look no further than Subra Travels.</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="lte-section-car-top">
    <div class="container">
      <p class="lte-intro-quote">
        Subra Travels is a Leading Car Rental Agency in West Tambaram, Chennai. Providing High Rated Travel and Tourism in Tamil Nadu with 24-hour dispatch, polite drivers, and budget-friendly deals.
      </p>
      <h2 class="lte-two-tone-h2">
        <span class="accent">Subra Travels</span>
        <span class="dark">chennai</span>
      </h2>
    </div>
  </section>

  <section class="lte-section-car-dark">
    <div class="container">
      <div class="lte-showcase-car-wrap">
        <img src="assets/images/showcase-car.jpg" alt="Luxury Chauffeur Driven Car Rental in Chennai - Subra Travels">
      </div>
    </div>
  </section>

  <section class="lte-deals-section">
    <div class="container">
      <div class="lte-deals-inner">
        <h4>FIND GREAT DEALS FOR <span>CAR RENTAL IN CHENNAI</span></h4>
        <p>
          Looking for reliable, clean, and affordable car rental in Tambaram and across Chennai? Subra Travels brings you well-maintained hatchbacks, sedans, SUVs, luxury limousines, tempo travellers, and Volvo coaches available 24 hours a day.
        </p>
        <p>
          Whether you need a quick Chennai Airport pickup, hourly corporate travel, a wedding convoy, or an outstation family pilgrimage across Tamil Nadu, our polite and experienced chauffeurs ensure safe, punctual journeys every single time.
        </p>
        <p>
          Choose flexible 5Hr/50Km, 10Hr/100Km, daily outstation, or monthly corporate contracts at transparent budget rates. Wait no more; we&rsquo;re just a click away! <a href="{BUSINESS['phone_href']}" style="color:var(--main);font-weight:700;">Call Now ({BUSINESS['phone_display']})</a>
        </p>
      </div>
    </div>
  </section>

  <section class="lte-fleets-section">
    <div class="container">
      <div class="lte-section-heading">
        <h6>Our Fleets</h6>
        <h3>Travel like a VIP with our expert drivers</h3>
        <div class="lte-heading-bar"></div>
      </div>

      <div class="lte-fleets-grid">
        {render_fleet_cards()}
      </div>

      <div class="lte-fleets-cta">
        <a href="#happy-clients" class="lte-btn">Happy Clients</a>
      </div>
    </div>
  </section>

  {render_reviews_section()}
  {render_partners_strip()}
"""
    return render_shell(
        "Subra Travels — Car Rental & Tour Packages in West Tambaram, Chennai",
        "Subra Travels in West Tambaram, Chennai. 4.2-star rated travel agency open 24 hours. Call +91 91766 04555 for cars, Innova, Tempo Traveller, and Volvo bus rentals.",
        "index.html",
        body,
    )


def build_about():
    body = f"""
  {render_inner_banner("ABOUT US", "About Us", "assets/images/slide-1.jpg")}
  <section class="lte-inner-section">
    <div class="container">
      <div class="lte-section-heading">
        <h6>Travel Agency in Tamil Nadu</h6>
        <h3>ABOUT SUBRA TRAVELS</h3>
        <div class="lte-heading-bar"></div>
      </div>
      <div style="max-width:860px;margin:0 auto 48px;text-align:center;">
        <p>
          Located at <strong>{BUSINESS['address']}</strong>, Subra Travels is a trusted 24-hour car rental and tour operator serving West Tambaram, Chennai, and all of South India. Backed by a <strong>4.2 &#9733; rating across 55 Google reviews</strong> and <strong>4.2/5 across 118 Justdial votes</strong>, we are committed to clean vehicles, transparent budget deals, and polite professional drivers.
        </p>
        <p>
          From compact Swift Dzire and Toyota Etios cabs to Innova Crysta, Mercedes-Benz luxury sedans, 12 &amp; 18-seater Tempo Travellers, and 41-seater Volvo coaches, our fleet covers every personal, pilgrimage, wedding, and corporate travel requirement.
        </p>
      </div>

      <div style="max-width:760px;margin:0 auto;background:#f8f9fc;padding:36px;border-radius:6px;border:1px solid #e6eaf2;">
        <h2 style="font-family:var(--font-headers);margin:0 0 18px;color:var(--black);">Our Mission</h2>
        <ul class="lte-check-list">
          <li><span class="check">&#10003;</span><span>Deliver 100% customer satisfaction with 24/7 dispatch support on {BUSINESS['phone_display']}.</span></li>
          <li><span class="check">&#10003;</span><span>Ensure superior passenger comfort, sanitized cabins, and highway safety on every trip.</span></li>
          <li><span class="check">&#10003;</span><span>Offer genuine value-for-money budget deals with transparent shed-to-shed tariff billing.</span></li>
          <li><span class="check">&#10003;</span><span>Provide dedicated corporate &amp; IT park employee transportation solutions across Chennai.</span></li>
          <li><span class="check">&#10003;</span><span>Create memorable family holidays, temple tours, and wedding travel experiences.</span></li>
          <li><span class="check">&#10003;</span><span>Maintain punctual pickups and courteous, uniformed, route-experienced chauffeurs.</span></li>
        </ul>
        <div style="margin-top:28px;text-align:center;">
          <a href="#happy-clients" class="lte-btn">Happy Clients</a>
        </div>
      </div>
    </div>
  </section>
  {render_reviews_section()}
  {render_partners_strip()}
"""
    return render_shell("About Us — Subra Travels Chennai", "About Subra Travels in West Tambaram, Chennai. Open 24 hours.", "about.html", body)


def build_tariff():
    body = f"""
  {render_inner_banner("Car Rental In Chennai - Tariff", "Tariff", "assets/images/car-rental-in-chennai-tariff.png")}
  <section class="lte-inner-section">
    <div class="container lte-content-layout">
      <div class="lte-main-article">
        <div class="lte-section-heading" style="text-align:center;margin-bottom:38px;">
          <h6>Our Fleets</h6>
          <h3>&ldquo;Travel like a VIP with our expert drivers&rdquo;</h3>
          <div class="lte-heading-bar"></div>
        </div>
        <div class="lte-fleets-grid">
          {render_fleet_cards()}
        </div>
      </div>
      {render_categories_sidebar("car-rental.html")}
    </div>
  </section>
"""
    return render_shell("Car Rental Tariff in Chennai — Subra Travels", "View complete car, tempo traveller, and bus rental tariff rates at Subra Travels Tambaram.", "car-rental.html", body)


def build_packages():
    body = f"""
  {render_inner_banner("One Day Tour Packages from Chennai", "Packages", "assets/images/hero-bus.jpg")}
  <section class="lte-inner-section">
    <div class="container lte-content-layout">
      <article class="lte-main-article">
        <div class="lte-article-hero-img">
          <img src="assets/images/hero-bus.jpg" alt="Tour Packages from Chennai - Subra Travels">
        </div>
        <h2>Local packages and outstation packages from Chennai</h2>
        <p>
          Subra Travels curates flexible sightseeing, pilgrimage, and weekend getaway tour packages departing from West Tambaram and anywhere across Chennai. Whether you are traveling as a couple, a joint family, or a 40-member group, we assign the right AC vehicle and experienced driver.
        </p>
        <h3>Local One-Day Packages from Chennai</h3>
        <p>
          Explore iconic coastal and heritage attractions in a single comfortable day trip: East Coast Road (ECR) sightseeing, DakshinaChitra Heritage Museum, Kovalam Beach, UNESCO monuments at Mahabalipuram, and the sacred Kamakshi Amman &amp; Ekambareswarar temples in Kanchipuram.
        </p>
        <p>
          We also provide specialized wedding guest shuttles, house-warming family transport, Tirupati Darshan round trips, Pondicherry weekend packages, Vellore Golden Temple visits, and multi-day Tamil Nadu &amp; Kerala temple and backwater circuits.
        </p>
        <div class="lte-booking-callout">
          <div>
            <strong>Custom Package Quote (Open 24 Hours)</strong>
            <p style="margin:4px 0 0;font-size:14px;">Call {BUSINESS['phone_display']} or WhatsApp for instant Tambaram pickup.</p>
          </div>
          <a href="{BUSINESS['whatsapp_href']}" target="_blank" rel="noopener" class="lte-btn lte-btn-whatsapp">Get Package Quote</a>
        </div>
      </article>
      {render_categories_sidebar("packages.html")}
    </div>
  </section>
"""
    return render_shell("One Day Tour Packages from Chennai — Subra Travels", "Local and outstation tour packages from West Tambaram, Chennai by Subra Travels.", "packages.html", body)


def build_contact():
    body = f"""
  {render_inner_banner("Contact", "Contact", "assets/images/service-employee.jpg")}
  <section class="lte-inner-section">
    <div class="container">
      <div class="lte-info-strip">
        <div class="lte-info-box">
          <div class="lte-info-icon">{ICONS['pin']}</div>
          <h4>Location</h4>
          <p><a href="{BUSINESS['maps_link']}" target="_blank" rel="noopener">{BUSINESS['address']}</a></p>
        </div>
        <div class="lte-info-box">
          <div class="lte-info-icon">{ICONS['phone']}</div>
          <h4>Phones</h4>
          <p><a href="{BUSINESS['phone_href']}">{BUSINESS['phone_display']}</a></p>
          <p><a href="{BUSINESS['whatsapp_href']}" target="_blank" rel="noopener">WhatsApp 24/7</a></p>
        </div>
        <div class="lte-info-box">
          <div class="lte-info-icon">{ICONS['star']}</div>
          <h4>Reviews</h4>
          <p><a href="{BUSINESS['google_url']}" target="_blank" rel="noopener">4.2 &#9733; (55 Google Reviews)</a></p>
          <p><a href="{BUSINESS['justdial_url']}" target="_blank" rel="noopener">4.2/5 Justdial &middot; 118 Votes</a></p>
        </div>
        <div class="lte-info-box">
          <div class="lte-info-icon">{ICONS['clock']}</div>
          <h4>Working Hours</h4>
          <p><strong>Open 24 Hours</strong></p>
          <p>Monday &ndash; Sunday</p>
        </div>
      </div>

      <div class="lte-map-wrap">
        <iframe
          title="Subra Travels West Tambaram Location Map"
          src="{BUSINESS['maps_embed']}"
          loading="lazy"
          referrerpolicy="no-referrer-when-downgrade">
        </iframe>
      </div>

      <div class="lte-contact-form-wrap">
        <div class="lte-section-heading" style="margin-bottom:12px;">
          <h6>Get In Touch</h6>
          <h3>Send Message</h3>
          <div class="lte-heading-bar"></div>
        </div>
        <p>Need a quick cab in West Tambaram, Chennai Airport pickup, or outstation quote? Send your trip details below or call {BUSINESS['phone_display']} anytime.</p>

        <form class="lte-contact-form" id="subra-contact-form">
          <div class="lte-form-row">
            <input type="text" name="field-name" placeholder="Your name" required>
            <input type="tel" name="field-phone" placeholder="Your phone number" required>
          </div>
          <input type="email" name="field-email" placeholder="Your email">
          <textarea name="field-message" rows="5" placeholder="Message (pickup location, destination, date &amp; vehicle preference)" required></textarea>
          <div>
            <button type="submit" class="lte-btn" style="min-width:180px;">Submit</button>
          </div>
          <div class="lte-form-status" id="subra-form-status"></div>
        </form>
      </div>
    </div>
  </section>
"""
    return render_shell("Contact Subra Travels — West Tambaram, Chennai", "Address, directions, 24-hour phone +91 91766 04555 and booking enquiry for Subra Travels.", "contact.html", body)


def build_kerala_boating_page():
    body = f"""
  {render_inner_banner("Kerala Boating Service", "Kerala Boating Service", "assets/images/kerala-boating-service.png")}
  <section class="lte-inner-section">
    <div class="container lte-content-layout">
      <article class="lte-main-article">
        <div class="lte-article-hero-img">
          <img src="assets/images/alleppey-kerala-boating-service.png" alt="Alleppey Kerala Boating Service - Subra Travels">
        </div>
        <h2>Kerala Boating Service</h2>
        <p>
          The god&rsquo;s own country Kerala is a getaway like no other with its ever enchanting boating services in the south Indian state. Alleppey, Kollam, Kumarakom, Kuttanad, and Kasaragod houseboat facilities are the top 5 backwater destinations in Kerala. The backwaters in Kerala are inclusive of artificial and natural canals, also lakes and rivers that stretch from north and south end of the state.
        </p>
        <p>
          Houseboats in Kerala are huge, slow-moving, yet the right choice to unwind and relax from the city&rsquo;s hustle and bustle. These houseboats are the new versions of traditional Kettuvallams that have been in practice for the transportation of goods and other travel purposes in the past. &lsquo;Kettu&rsquo; means to tie and Vallam means &lsquo;Country boats&rsquo; or just &lsquo;boats&rsquo; and refers to the houseboats as they are tied with a rope for a long period.
        </p>
        <p>
          It&rsquo;s never too late to get yourself and the family an unforgettable experience, plan today and come explore the beautiful backwaters in no time. We bring you the best house boating experience in the entire country. Kerala is undoubtedly a tourism paradise offering unmatchable experience with its world-famous backwaters. We offer you packages that give everyone a rich experience of boating in Kerala backwater at an affordable price rates.
        </p>
        <div class="lte-booking-callout">
          <div>
            <strong>Book Kerala Houseboat &amp; Cab Packages with Subra Travels</strong>
            <p style="margin:4px 0 0;font-size:14px;">West Tambaram, Chennai &middot; Open 24 Hours &middot; {BUSINESS['phone_display']}</p>
          </div>
          <div style="display:flex;gap:12px;flex-wrap:wrap;">
            <a href="{BUSINESS['phone_href']}" class="lte-btn">Call Now</a>
            <a href="{BUSINESS['whatsapp_href']}" target="_blank" rel="noopener" class="lte-btn lte-btn-whatsapp">WhatsApp</a>
          </div>
        </div>
      </article>
      {render_categories_sidebar("kerala-boating-service-alleppey.html")}
    </div>
  </section>
"""
    return render_shell(
        "Kerala Boating Service Alleppey — Subra Travels",
        "We offer Kerala Boating Service Alleppey and houseboat backwater packages from Chennai with Subra Travels.",
        "kerala-boating-service-alleppey.html",
        body,
    )


def build_article_page(slug: str, title: str, crumb: str, hero_img: str, paragraphs: list, gallery: list = None, banner_img: str = None, full_article_img: bool = False):
    gallery_html = ""
    if gallery:
        imgs = "".join(f'<img src="{g}" alt="{html.escape(title)}">' for g in gallery)
        gallery_html = f'<div class="lte-gallery-grid">{imgs}</div>'

    paras_html = "".join(f"<p>{p}</p>" for p in paragraphs)
    banner_src = banner_img or hero_img
    img_wrap_cls = "lte-article-hero-img lte-article-hero-img--full" if full_article_img else "lte-article-hero-img"
    body = f"""
  {render_inner_banner(title, crumb, banner_src)}
  <section class="lte-inner-section">
    <div class="container lte-content-layout">
      <article class="lte-main-article">
        <div class="{img_wrap_cls}">
          <img src="{hero_img}" alt="{html.escape(title)} - Subra Travels">
        </div>
        {gallery_html}
        <h2>{html.escape(title)}</h2>
        {paras_html}
        <div class="lte-booking-callout">
          <div>
            <strong>Book {html.escape(title)} with Subra Travels</strong>
            <p style="margin:4px 0 0;font-size:14px;">West Tambaram, Chennai &middot; Open 24 Hours &middot; {BUSINESS['phone_display']}</p>
          </div>
          <div style="display:flex;gap:12px;flex-wrap:wrap;">
            <a href="{BUSINESS['phone_href']}" class="lte-btn">Call Now</a>
            <a href="{BUSINESS['whatsapp_href']}" target="_blank" rel="noopener" class="lte-btn lte-btn-whatsapp">WhatsApp</a>
          </div>
        </div>
      </article>
      {render_categories_sidebar(slug)}
    </div>
  </section>
"""
    return render_shell(f"{title} — Subra Travels Chennai", f"{title} in Chennai by Subra Travels, West Tambaram. Open 24 hours.", slug, body)


def build_vehicle_page(v: dict):
    slides_html = "".join(
        f'<div class="lte-carousel-slide"><img src="{img}" alt="{html.escape(v["name"])}"></div>'
        for img in v["gallery"]
    )
    dots_html = "".join(
        f'<button type="button" class="lte-carousel-dot{" active" if i == 0 else ""}" aria-label="Image {i+1}"></button>'
        for i in range(len(v["gallery"]))
    )
    rows_html = "".join(
        f"<tr><td>{html.escape(k)}</td><td><strong>{html.escape(val)}</strong></td></tr>"
        for k, val in v["tariffs"]
    )

    body = f"""
  {render_inner_banner(v['name'], v['name'], "assets/images/showcase-car.jpg")}
  <section class="lte-inner-section">
    <div class="container lte-content-layout">
      <article class="lte-main-article">
        <div class="lte-vehicle-carousel">
          <div class="lte-carousel-track">
            {slides_html}
          </div>
          <button type="button" class="lte-carousel-arrow prev" aria-label="Previous image">&lsaquo;</button>
          <button type="button" class="lte-carousel-arrow next" aria-label="Next image">&rsaquo;</button>
          <div class="lte-carousel-dots">
            {dots_html}
          </div>
        </div>

        <h2>{html.escape(v['name'])} Rental in Chennai</h2>
        <p>{html.escape(v['desc'])} Seating capacity: <strong>{html.escape(v['seats'])}</strong>.</p>

        <h3>Pricing Options</h3>
        <table class="lte-pricing-table">
          <thead>
            <tr>
              <th>City Trips / Transfers</th>
              <th>Amount</th>
            </tr>
          </thead>
          <tbody>
            {rows_html}
          </tbody>
        </table>

        <h3>Out Station Coverage</h3>
        <p>{html.escape(v['outstation'])}</p>

        <h3>Terms &amp; Conditions</h3>
        <ul class="lte-check-list">
          <li><span class="check">&#10003;</span><span>Distance &amp; time calculated on a Shed-to-Shed (West Tambaram garage) basis.</span></li>
          <li><span class="check">&#10003;</span><span>Tariff excludes toll charges, airport/venue parking fees, and interstate permit charges.</span></li>
          <li><span class="check">&#10003;</span><span>GST 5% applicable extra as per government norms.</span></li>
          <li><span class="check">&#10003;</span><span>24/7 booking desk available at {BUSINESS['address']}.</span></li>
        </ul>

        <div class="lte-booking-callout">
          <div>
            <strong>Direct Booking &amp; Availability</strong>
            <p style="margin:4px 0 0;font-size:14px;">Call {BUSINESS['phone_display']} (Open 24 Hours) to reserve {html.escape(v['name'])}.</p>
          </div>
          <div style="display:flex;gap:12px;flex-wrap:wrap;">
            <a href="{BUSINESS['phone_href']}" class="lte-btn">Call {BUSINESS['phone_display']}</a>
            <a href="{BUSINESS['whatsapp_href']}" target="_blank" rel="noopener" class="lte-btn lte-btn-whatsapp">Book on WhatsApp</a>
          </div>
        </div>
      </article>

      {render_fleets_sidebar(v['slug'])}
    </div>
  </section>
"""
    return render_shell(
        f"{v['name']} Car Rental in Chennai — Subra Travels",
        f"Book {v['name']} in West Tambaram & Chennai with Subra Travels. Transparent tariff and 24-hour dispatch.",
        v["slug"],
        body,
    )


def write_page(filename: str, content: str):
    path = os.path.join(ROOT, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {filename}")


def main():
    write_page("index.html", build_index())
    write_page("about.html", build_about())
    write_page("car-rental.html", build_tariff())
    write_page("packages.html", build_packages())
    write_page("contact.html", build_contact())

    # 3 Service Pages
    write_page(
        "corporate-car-rental-in-chennai.html",
        build_article_page(
            "corporate-car-rental-in-chennai.html",
            "Corporate Car Rental In Chennai",
            "Corporate Car Rental In Chennai",
            "assets/images/corporate-article.png",
            [
                "When traveling in groups for either business or leisure, using an economy car rental service will be more cost-effective in many instances. Choosing to rent a car is way more beneficial compared to buying your own vehicle as the maintenance costs add up to a whole new level. Subra Travels is a leading service provider of corporate car rental in Chennai; our customers laud us as a reputable, local transportation service provider in Chennai.",
                "Our teams of skilful drivers help you to navigate unfamiliar areas in the city with ease and get you where you need to go much quicker and safer. Booking a car for rental at the last-minute in a metropolitan city can be cumbersome and extremely stressful.",
                "We help business owners and corporates to tackle these issues by providing an effective solution with our in-house systems and processes. We have a range of vehicles which include cars, tempo travellers, mini buses, Volvo buses and many others. Contact Subra Travels now and get a quote for corporate travel service.",
            ],
            banner_img="assets/images/corporate-banner.png",
            full_article_img=True,
        ),
    )

    write_page(
        "employee-transportation-services-in-chennai.html",
        build_article_page(
            "employee-transportation-services-in-chennai.html",
            "Employee Transportation Services in Chennai",
            "Employee Transport",
            "assets/images/service-employee.jpg",
            [
                "Ensure safe, punctual daily commutes for your workforce with Subra Travels' end-to-end employee shuttle and roster cab services across Chennai.",
                "Our fleet ranges from Swift Dzire and Toyota Etios sedans for shift-based pickups to 12-seater Force Urbania, Tempo Travellers, and 36/41-seater luxury buses for bulk corporate routes.",
                "With 24-hour operations near Annai Arul Hospital, West Tambaram, we support round-the-clock IT, BPO, and industrial shifts with verified drivers and GPS-ready routing.",
            ],
        ),
    )

    write_page(
        "bridal-car-rental-in-chennai.html",
        build_article_page(
            "bridal-car-rental-in-chennai.html",
            "Bridal Car Rental In Chennai",
            "Bridal Car Rental In Chennai",
            "assets/images/bridal-collage.png",
            [
                "Professional chauffeurs, gracious attendants, and spectacular cars are the entrance you have always wanted to make at your wedding. One of the most important days of your life is your wedding. Are you preparing for your wedding and looking for a bridal car rental in Chennai? Entering your wedding hall in a luxury car is a once-in-a-lifetime experience for everyone. Make wedding car rental services from Subra Luxury Car Rental to have a memorable and special experience.",
                "Our experienced drivers contribute to your safety while driving in rented cars. As part of our Wedding car rental in Chennai, we can also assist you with car decoration. For weddings, we offer special bridal packages on an hourly basis. Hire from our fleet of Wedding cars in Chennai for your wedding at a low cost and experience luxury at its finest.",
                "We offer all the top varieties of premium cars to help you fulfil your dreams effortlessly. Some of our luxury services are Benz wedding car rental, Audi wedding car rental, Jaguar wedding car rental, etc. Your dream car might be anything, but we are here to serve you with the best in all possible ways. Subra Travels is your trusted bridal car rental service provider in Chennai, so contact us to acquire more benefits.",
            ],
            banner_img="assets/images/bridal-banner.png",
            full_article_img=True,
        ),
    )

    # 6 Category Pages
    write_page(
        "luxury-car-rental-in-chennai.html",
        build_article_page(
            "luxury-car-rental-in-chennai.html",
            "Luxury Car Rental in Chennai",
            "Luxury Car Rental",
            "assets/images/fleet-benz-e-class.png",
            [
                "Experience executive-class comfort with Subra Travels' luxury fleet featuring Mercedes-Benz E-Class, Mercedes-Benz S-Class, Toyota Corolla Altis, Honda City, and Toyota Fortuner.",
                "Ideal for VIP airport transfers, corporate hospitality, diplomatic visits, and high-profile wedding arrivals across Chennai.",
            ],
        ),
    )

    write_page(
        "volvo-bus-rental-in-chennai.html",
        build_article_page(
            "volvo-bus-rental-in-chennai.html",
            "Volvo Bus Rental in Chennai",
            "Volvo Bus Rental",
            "assets/images/fleet-bus-41.png",
            [
                "Travel in superior highway comfort with our 35-, 41-, and 45-seater air-conditioned Volvo luxury coaches equipped with pushback seating and spacious luggage bays.",
                "Perfect for corporate offsites, destination weddings, educational tours, and multi-day Tamil Nadu, Pondicherry, Tirupati, and Kerala group journeys.",
            ],
        ),
    )

    write_page(
        "mini-bus-rental-in-chennai.html",
        build_article_page(
            "mini-bus-rental-in-chennai.html",
            "Mini Bus Rental in Chennai",
            "Mini Bus Rental",
            "assets/images/fleet-tempo-18.png",
            [
                "Subra Travels provides clean, well-maintained 18-seater and 21-seater AC minibuses ideal for medium-sized family functions, temple visits, and staff outings.",
                "Enjoy transparent per-day and per-kilometer pricing with courteous drivers experienced in both city traffic and ghat road routes.",
            ],
        ),
    )

    write_page(
        "innova-car-rental-in-chennai.html",
        build_article_page(
            "innova-car-rental-in-chennai.html",
            "Innova Car Rental in Chennai",
            "Innova Car Rental",
            "assets/images/fleet-toyota-innova-crysta.png",
            [
                "Rent Toyota Innova, Innova Crysta, and Innova Hycross in West Tambaram & Chennai for 5Hr/50Km, 10Hr/100Km city packages or outstation trips.",
                "Known for spacious 7-seater comfort, dual AC cooling, and smooth highway ride quality for families and corporate executives alike.",
            ],
        ),
    )

    write_page(
        "tempo-traveller-rental-in-chennai.html",
        build_article_page(
            "tempo-traveller-rental-in-chennai.html",
            "Tempo Traveller Rental in Chennai",
            "Tempo Traveller Rental",
            "assets/images/fleet-tempo-12.png",
            [
                "Our 12-seater Force Urbania and 12/18-seater Luxury Tempo Travellers offer plush pushback seating, charging points, and strong cabin AC for South India tours.",
                "Transparent tariff starting at Rs 2,500 for 5Hr/50Km or Rs 22/km outstation with reliable 24-hour Tambaram dispatch.",
            ],
        ),
    )

    write_page(
        "kerala-boating-service-alleppey.html",
        build_kerala_boating_page(),
    )

    # 16 Individual Vehicle Pages
    for v in FLEETS:
        write_page(v["slug"], build_vehicle_page(v))

    print(f"Total HTML files generated: {5 + 3 + 6 + len(FLEETS)}")


if __name__ == "__main__":
    main()
