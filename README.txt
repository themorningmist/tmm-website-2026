THE MORNING MIST — WEBSITE
==========================
A fast, plain HTML/CSS/JS website. No database, no build step, no Squarespace
code. Upload this whole folder to any web host and it works.

BEFORE YOU UPLOAD — 2 THINGS TO DO
----------------------------------
1) ADD YOUR PHOTOS (required)
   Photos are not included in this folder. They live in category folders:
       images/rain-drops/   images/dew-drops/    images/ocean-waves/
       images/around-tmm/   images/views/        images/wayanad/
       images/photo-wall/   images/news/         images/site/
   File names are the same as on your old site. (A few photos named
   image-asset.jpeg have a number added, e.g. image-asset-2.jpeg, because
   several share that name.) images/_image-map.csv lists every photo's old
   and new location.

   If you have NOT downloaded the photos yet:
       python3 download-images.py
   It fetches every photo from your Squarespace site straight into the right
   folder (run it while Squarespace is still live). If some fail, run it
   again. If you see certificate errors: python3 download-images.py --insecure

   If you ALREADY have the photos in the old layout (long numbered folders
   inside "images"):
       python3 reorganize-images.py
   It moves them into the category folders. No download needed. (Add --copy
   to keep your originals.)

   Then run:  python3 check-images.py   to confirm nothing is missing.
   Tip: photos can be large. Before launch, resize them to about 2000px wide
   (for example with squoosh.app) to make the site load faster.

2) CONNECT YOUR FORMS (recommended)
   Open assets/js/config.js and follow the instructions at the top. Create a
   free form at Formspree, Basin or Getform and paste its URL for the
   reservation, contact and newsletter forms.
   Until you do, the forms open the visitor's email app with their details
   filled in, addressed to info@themorningmist.in.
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
images/           Your photos, in category folders (see step 1)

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

DIGITAL BUSINESS CARD (card.html)
---------------------------------
card.html is a one-screen contact card for a QR code / short link, e.g.
https://www.themorningmist.in/card.html . It is not linked from the main site,
is not in sitemap.xml, and asks search engines not to index it.

  card.html                       the page (calls, WhatsApp with ready-typed
                                  message, email, website, directions,
                                  Facebook, Instagram, save to contacts)
  the-morning-mist.vcf            "Save to contacts" file - keep next to card.html
  assets/img/card-logo.png        banner logo
  assets/img/card-bg-phone.jpg    soft photo behind the card on phones
  assets/img/card-bg-desktop.jpg  photo behind the card on computer screens
                                  (replace either file, keeping its name; how
                                  strong the photo looks is set by the numbers
                                  in the 'body::before' lines near the end of
                                  card.html)
  images/card/                    small copies of cottage photos (made by
                                  make-card-thumbs.py)

To change numbers, email or links, edit card.html (and the .vcf file).

ANNOUNCEMENT BANNER (home page)
-------------------------------
assets/banner_text.txt controls a scrolling banner across the top of index.html.
  - File empty (or only blank lines): no banner is shown.
  - File has text: the banner appears and scrolls. Several lines are joined
    with a bullet between them. Plain text only (HTML tags are shown as typed).
  - Save the file as UTF-8 so symbols and emoji display correctly.
  - To turn it off again, delete the text and save the file empty.
Hovering with a mouse pauses it; on a phone, tapping it pauses/resumes it.
Visitors who have "reduce motion" switched on see the text still, not scrolling.
Files: assets/banner_text.txt, assets/css/banner.css, assets/js/banner.js
(only index.html loads them).