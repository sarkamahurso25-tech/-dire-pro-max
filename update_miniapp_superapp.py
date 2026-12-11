import os

miniapp_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>DIRE PRO MAX - Telebirr Mini-App</title>
  <link rel="icon" type="image/svg+xml" href="/static/img/dire_pro_max_icon.svg" />
  <link rel="manifest" href="/static/telebirr-miniapp.json" />
  <meta name="theme-color" content="#76bc21" />
  <style>
    :root {
      --tb-green: #76bc21;
      --tb-green-dark: #0f763e;
      --glass-bg: rgba(255, 255, 255, 0.72);
      --glass-card: rgba(255, 255, 255, 0.84);
      --glass-border: rgba(255, 255, 255, 0.75);
      --ink: #0f241b;
      --muted: #4b6358;
    }

    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      min-height: 100vh;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
      color: var(--ink);
      background:
        radial-gradient(circle at 12% 10%, rgba(118, 188, 33, 0.25), transparent 40%),
        radial-gradient(circle at 88% 15%, rgba(15, 118, 62, 0.18), transparent 42%),
        linear-gradient(160deg, #f3faf0 0%, #e7f5ec 55%, #f4f9f6 100%);
      padding-bottom: 84px;
    }

    .superapp-header {
      position: sticky;
      top: 0;
      z-index: 30;
      background: linear-gradient(135deg, #76bc21 0%, #4ea822 55%, #0f763e 100%);
      color: #ffffff;
      padding: 14px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      box-shadow: 0 8px 24px rgba(15, 118, 62, 0.22);
    }

    .brand-row {
      display: flex;
      align-items: center;
      gap: 11px;
    }

    .app-badge-icon {
      width: 44px;
      height: 44px;
      border-radius: 12px;
      object-fit: cover;
      background: #ffffff;
      border: 2px solid rgba(255, 255, 255, 0.85);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.16);
    }

    .brand-title {
      margin: 0;
      font-size: 17px;
      font-weight: 800;
      letter-spacing: 0.3px;
      line-height: 1.15;
    }

    .brand-sub {
      margin: 2px 0 0;
      font-size: 11px;
      opacity: 0.92;
      font-weight: 500;
    }

    .pill-tag {
      background: rgba(255, 255, 255, 0.22);
      backdrop-filter: blur(10px);
      border: 1px solid rgba(255, 255, 255, 0.45);
      color: #ffffff;
      font-size: 11px;
      font-weight: 700;
      padding: 5px 10px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .wrap {
      max-width: 720px;
      margin: 0 auto;
      padding: 14px;
    }

    .banner-glass {
      background: var(--glass-bg);
      backdrop-filter: blur(18px) saturate(150%);
      -webkit-backdrop-filter: blur(18px) saturate(150%);
      border: 1px solid var(--glass-border);
      border-radius: 18px;
      padding: 14px 16px;
      margin-bottom: 14px;
      box-shadow: 0 12px 28px rgba(15, 118, 62, 0.1);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .banner-glass h2 {
      margin: 0 0 4px;
      font-size: 15px;
      font-weight: 800;
      color: var(--tb-green-dark);
    }

    .banner-glass p {
      margin: 0;
      font-size: 12.5px;
      color: var(--muted);
      line-height: 1.4;
    }

    .search-box {
      width: 100%;
      padding: 11px 14px;
      border-radius: 14px;
      border: 1px solid rgba(15, 118, 62, 0.22);
      background: rgba(255, 255, 255, 0.85);
      backdrop-filter: blur(12px);
      font-size: 14px;
      color: var(--ink);
      margin-bottom: 14px;
      outline: none;
    }

    .search-box:focus {
      border-color: var(--tb-green-dark);
      box-shadow: 0 0 0 3px rgba(118, 188, 33, 0.25);
    }

    .auction-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
      gap: 14px;
    }

    .glass-card {
      background: var(--glass-card);
      backdrop-filter: blur(18px) saturate(150%);
      -webkit-backdrop-filter: blur(18px) saturate(150%);
      border: 1px solid var(--glass-border);
      border-radius: 18px;
      padding: 14px;
      box-shadow: 0 12px 28px rgba(15, 55, 35, 0.09);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 10px;
      transition: transform 0.22s ease, box-shadow 0.22s ease;
    }

    .glass-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 16px 32px rgba(15, 118, 62, 0.14);
    }

    .card-thumb {
      width: 100%;
      height: 158px;
      object-fit: cover;
      border-radius: 13px;
      background: #eaf5ed;
    }

    .card-title {
      margin: 0;
      font-size: 16px;
      font-weight: 800;
      color: var(--ink);
    }

    .meta-row {
      display: flex;
      justify-content: space-between;
      font-size: 12.5px;
      color: var(--muted);
      font-weight: 600;
    }

    .price-pill {
      color: var(--tb-green-dark);
      font-weight: 800;
    }

    .btn-super {
      position: relative;
      overflow: hidden;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 100%;
      padding: 11px 14px;
      border: none;
      border-radius: 13px;
      background: linear-gradient(135deg, #76bc21, #0f763e);
      color: #ffffff;
      font-weight: 800;
      font-size: 13.5px;
      text-decoration: none;
      cursor: pointer;
      box-shadow: 0 8px 18px rgba(15, 118, 62, 0.24);
      transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .btn-super:hover {
      transform: translateY(-1.5px);
      box-shadow: 0 12px 22px rgba(15, 118, 62, 0.3);
    }

    .btn-super:active {
      transform: scale(0.98);
    }

    .empty-box {
      background: var(--glass-bg);
      border: 1px solid var(--glass-border);
      border-radius: 18px;
      padding: 24px;
      text-align: center;
      color: var(--muted);
    }

    .bottom-nav {
      position: fixed;
      left: 0;
      right: 0;
      bottom: 0;
      z-index: 35;
      background: rgba(255, 255, 255, 0.9);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      border-top: 1px solid rgba(15, 118, 62, 0.16);
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      padding: 8px 6px;
      box-shadow: 0 -6px 20px rgba(0, 0, 0, 0.06);
    }

    .nav-item {
      text-align: center;
      text-decoration: none;
      color: var(--muted);
      font-size: 11.5px;
      font-weight: 700;
      padding: 4px;
      border-radius: 10px;
    }

    .nav-item.active {
      color: var(--tb-green-dark);
      background: rgba(118, 188, 33, 0.14);
    }
  </style>
</head>
<body>
  <header class="superapp-header">
    <div class="brand-row">
      <img src="/static/img/dire_pro_max_icon.svg" alt="DIRE PRO MAX" class="app-badge-icon" />
      <div>
        <h1 class="brand-title">DIRE PRO MAX</h1>
        <p class="brand-sub">Telebirr SuperApp Mini-App</p>
      </div>
    </div>
    <span class="pill-tag">LIVE AUCTIONS</span>
  </header>

  <main class="wrap">
    <section class="banner-glass">
      <div>
        <h2>Lowest Unique Confirmed Bid</h2>
        <p>Select an active auction item inside Telebirr SuperApp to submit your bid and complete payment.</p>
      </div>
      <img src="/static/img/dire_pro_max_icon.svg" alt="Icon" style="width:46px;height:46px;border-radius:12px;flex-shrink:0;" />
    </section>

    <input id="searchInput" type="text" class="search-box" placeholder="Search active auction items..." oninput="filterAuctions()" />

    <div id="auctionsContainer" class="auction-grid">
      <div class="empty-box">Loading active auctions...</div>
    </div>
  </main>

  <nav class="bottom-nav">
    <a href="/" class="nav-item">Home</a>
    <a href="/auctions" class="nav-item">All Auctions</a>
    <a href="/miniapp" class="nav-item active">Mini-App</a>
  </nav>

  <script>
    let allAuctions = [];

    function renderAuctions(list) {
      const container = document.getElementById("auctionsContainer");
      if (!Array.isArray(list) || list.length === 0) {
        container.innerHTML = '<div class="empty-box">No active auctions available right now.</div>';
        return;
      }

      container.innerHTML = list.map((a) => {
        const title = a.title || a.product_name || ("Auction #" + a.id);
        const img = a.image_url || "/static/img/dire_pro_max_icon.svg";
        const minBid = a.minimum_bid !== undefined && a.minimum_bid !== null ? a.minimum_bid : "-";
        const fee = a.service_fee !== undefined && a.service_fee !== null ? a.service_fee : "-";
        return `
          <article class="glass-card">
            <img src="${img}" alt="${title}" class="card-thumb" onerror="this.src='/static/img/dire_pro_max_icon.svg'" />
            <div>
              <h3 class="card-title">${title}</h3>
            </div>
            <div class="meta-row">
              <span>Min Bid: <strong class="price-pill">${minBid} ETB</strong></span>
              <span>Fee: <strong>${fee} ETB</strong></span>
            </div>
            <a href="/miniapp/auction/${a.id}" class="btn-super">Open &amp; Bid Now</a>
          </article>
        `;
      }).join("");
    }

    function filterAuctions() {
      const q = (document.getElementById("searchInput").value || "").trim().toLowerCase();
      if (!q) {
        renderAuctions(allAuctions);
        return;
      }
      const filtered = allAuctions.filter((a) => {
        const title = String(a.title || a.product_name || "").toLowerCase();
        return title.includes(q);
      });
      renderAuctions(filtered);
    }

    async function loadAuctions() {
      try {
        const res = await fetch("/api/miniapp/auctions");
        const data = await res.json();
        allAuctions = Array.isArray(data.auctions) ? data.auctions : (Array.isArray(data) ? data : []);
        renderAuctions(allAuctions);
      } catch (err) {
        document.getElementById("auctionsContainer").innerHTML =
          '<div class="empty-box">Unable to load auctions right now. Please try again.</div>';
      }
    }

    loadAuctions();
  </script>
</body>
</html>
"""

open(r"DIRE_PRO_MAX\templates\miniapp.html", "w", encoding="utf-8").write(miniapp_html.strip())
print("UPDATED_MINIAPP_HTML_OK")
