THE MORNING MIST — WEBSITE
==========================
A fast, plain HTML/CSS/JS website. No database, no build step, no Squarespace
code. Upload this whole folder to any web host and it works.

BEFORE YOU UPLOAD — 2 THINGS TO DO
----------------------------------
1) ADD YOUR PHOTOS (required)
   Photos are not included in this folder. The easiest way to get all 149:
       python3 download-images.py
   (run it in this folder while your Squarespace site is still live). It
   downloads every photo the site needs into "images", skipping any you
   already have. If some fail, run it again. If you see certificate errors,
   run:  python3 download-images.py --insecure
   Then run:  python3 check-images.py   to confirm nothing is missing.
   (Why not wget? Squarespace loads many photos through JavaScript, so a
   normal wget copy misses them. images/_image-urls.txt lists every photo
   address if you prefer a download manager.)
   Tip: photos can be large. Before launch, resize them to about 2000px wide
   (for example with squoosh.app) to make the site load faster.

2) CONNECT YOUR FORMS (recommended)
   Open assets/js/config.js and follow the instructions at the top. Create a
   free form at Formspree, Basin or Getform and paste its URL for the
   reservation, contact and newsletter forms.
   Until you do, the forms open the visitor's email app with their details
   filled in, addressed to info@themorningmist.com.
   For newsletters, a service such as Mailchimp or Brevo can give you a form URL.
   (Note: on the old Squarespace site the newsletter box was not connected to
   any storage, so it was not collecting sign-ups.)

TRY IT ON YOUR COMPUTER
-----------------------
Open a terminal in this folder and run:   python3 -m http.server 8000
then visit http://localhost:8000 in your browser.
(Double-clicking index.html also works for browsing, but use the line above
for the most accurate preview.)

HOSTING
-------
Works on Netlify, Cloudflare Pages, GitHub Pages, Vercel, or any ordinary
web hosting (upload via FTP / the file manager). Point your domain to the host.
 - _redirects  keeps your OLD Squarespace links working on Netlify / Cloudflare
               Pages (for example /contact-us goes to /contact.html).
 - .htaccess   does the same on Apache hosting.
 - sitemap.xml and robots.txt are included for search engines.

WHAT'S IN THE FOLDER
--------------------
index.html        Home
cottages.html     Cottages: Rain Drops, Dew Drops, Ocean Waves, tariffs, reservation form
facilities.html   Facilities, policies, guest guidelines
gallery.html      All photos, with filters and a full-size viewer
wayanad.html      Wayanad guide: distances, attractions, photos
contact.html      Directions, road distances, map, contact and newsletter forms
restaurant.html   Moonlight Restaurant
blog.html + blog/ TMM News (6 posts)
assets/           Styles, scripts, fonts (self-hosted), logo
images/           YOUR PHOTOS GO HERE

EDITING
-------
Pages are ordinary HTML: open any .html file in a text editor and change the
text. Colours and fonts are at the top of assets/css/style.css.

FONTS
-----
Life Savers (headings, as on your original site) and Open Sans (body) are
included in assets/fonts, so there is no dependency on Google or Squarespace.
The original navigation font (Proxima Nova, from Adobe Fonts) cannot be
re-used outside Squarespace, so Open Sans is used instead.
