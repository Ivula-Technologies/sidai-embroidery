# Sidai Embroidery website: setup notes

Built by Ivula Technologies from the photos, videos and brand poster the owner sent on WhatsApp (4 Dec 2026).

## What it is
Five pages (Home, What we stitch, Our work, About, Order) plus a 404 page. Plain HTML/CSS/JS: no database, no build step on the server. Runs on any cPanel plan or on Vercel.
- Brand from the poster: navy, gold and maroon; "Sidai" script wordmark with EMBROIDERY in capitals; tagline "Stitching identity. Delivering excellence."
- Her own videos play as muted loops (hero, workshop strip, service sections). Videos are compressed (about 9 MB in total, each loads only when it scrolls into view, and phones on data saver get the still picture).
- Order page: a form (item, quantity, text to stitch, colours, date, collect or delivery) that opens WhatsApp with the order already typed.
- Floating WhatsApp button on every page; every service has its own pre-typed WhatsApp message.
- No testimonials, no client logos, no numbers. The poster's sample brands (Kabarak, Acacia Lodge, Sunrise Hotel) are NOT used. School and hotel cards show a drawn "Sample layout" until real photos exist.

## Upload to cPanel
1. cPanel > File Manager > public_html of the domain.
2. Upload sidai-embroidery-website.zip, then Extract. Files sit at the top of the zip so they land straight in public_html (turn on "Show hidden files" to see .htaccess).
3. Run AutoSSL so the site opens on https (.htaccess redirects to https).

## Filling in the contact details
Open tools/build.py, fill the CONFIG block at the top (WHATSAPP, PHONE, EMAIL, LOCATION, MAP_LINK, HOURS, socials, DOMAIN), then run `python3 tools/build.py` (pages are written to the repo root) and commit; Vercel redeploys main. Until WHATSAPP is set, WhatsApp buttons open WhatsApp with the message typed but no chat chosen, and the Order page shows "To be added".

## Still needed from the owner
1. DONE: owner Constine Chepchirchir; shop WhatsApp/phone 0792 573 840 (replaced 0798 482 237 on 7 Dec); location Narok town, opposite Chambai Hotel. Still need an email if she has one.
2. Shop location (and a Google Maps pin), and opening hours.
3. Domain name she wants (e.g. sidaiembroidery.co.ke), or confirm a free Vercel link for now.
4. Logo file if she has one (PNG/SVG). The site uses a typed wordmark matching the poster for now.
5. Instagram / Facebook links (TikTok DONE: @sidai.embroidery).
6. Photos of school crests/labels and hotel towels she has actually done, to replace the two "Sample layout" cards.
7. Her name and a line or two of her story for the About page (optional).
8. OK to show these customer pieces: the "Asante from KHOPAK" branded blankets and the name blankets (Tiarah Angel, Tyrell). If not, we swap them out.
9. Confirm she delivers (and where), and roughly how long an order takes.
10. Prices or "from" prices if she wants them on the site (none shown now).

## Media
Photos: assets/img/ (jpg + webp). Videos + posters: assets/media/ (H.264 MP4, faststart; hero clips have no sound; gallery clips keep her sound).
One of her videos was sent twice (7.50.11 and 7.50.17 are the same file); it is used once.
