# Newton Lab website

A plain static website: just HTML, CSS and a little JavaScript. There is no database, no build step and no subscription. Any free static host can serve it (GitHub Pages, Cloudflare Pages, Netlify).

## What's where

| File | Page |
|---|---|
| `index.html` | Home (www.newton-lab.uk/) |
| `research/index.html` | /research |
| `publications/index.html` | /publications |
| `team/index.html` | /team |
| `opportunities/index.html` | /opportunities |
| `404.html` | Shown for any address that doesn't exist |
| `assets/style.css` | All styling (colours are at the top) |
| `images/molecular-cell-cover-*.jpg` | The homepage cover art (two sizes, so phones download the smaller one) |
| `sitemap.xml`, `robots.txt` | Help search engines find every page |
| `CNAME` | Tells GitHub Pages to use www.newton-lab.uk |

The URLs match the old Squarespace site, so any links and search rankings you already have keep working.

## Adding photos

Download the photos from your Squarespace site before you cancel it (right-click > Save image), then put them in these places with these exact names:

- Team photos (square, about 300×300 px, JPG): `images/team/matt-newton.jpg`, `images/team/ellen-allwood.jpg`, `images/team/mark-greensill.jpg`, `images/team/sylvia-whittle.jpg`, `images/team/marina-maican.jpg`, `images/team/imogen-tose.jpg`, `images/team/jamie-gibbin.jpg`, `images/team/soong-s-hee.jpg`, `images/team/henry-medhurst.jpg`, and for former members `images/team/rose-thomas.jpg`, `images/team/ben-stewart-miles.jpg`, `images/team/james-large.jpg`, `images/team/libby-holmes.jpg`, `images/team/frances-booth.jpg`
- Research figures: `images/research/lambda-sytox.jpg` (Lambda DNA with Sytox Orange) and `images/research/cas9-off-target.jpg` (Cas9 off-target binding)
- Publication figures (landscape, about 800×600 px): `images/publications/<name>.jpg`, where `<name>` is the `slug` listed for each paper in `publications/index.html` (the `id` on each entry, e.g. `cas9-supercoiling-2023`). Until a figure exists, a grey panel with the journal name shows in its place.

Until a photo exists, team members show their initials and the research figure is hidden, so nothing looks broken.

Keep images under about 200 KB each (use https://squoosh.app to shrink them). Small images are a ranking factor.

## Common edits

Open the file in any text editor, or edit it directly on GitHub with the pencil icon.

- **New paper**: in `publications/index.html`, copy an existing `<li>…</li>` block and change the title, link, journal and year. If it's one of your three most recent papers, update the "Recent papers" list in `index.html` too.
- **New team member**: in `team/index.html`, copy a `<li class="person">…</li>` block. Change the initials, name, role, email and photo filename.
- **New PhD project**: in `opportunities/index.html`, copy a `<li><h3>…</h3><p>…</p></li>` block inside `<ul class="positions">`.
- After any change, update the `<lastmod>` date in `sitemap.xml`.

## Previewing on your own computer

Because links start with `/`, double-clicking `index.html` won't load the styles. Instead, open a terminal in this folder and run:

    python3 -m http.server

Then go to http://localhost:8000

## Adding news

News items live in `news/index.html` (all items) and `index.html` (the three newest, under "Latest news"). To add one, copy an existing `<li class="news-item">…</li>` block to the top of the list in both files and change the type and date line, the title and the text. Or just ask Claude to add it.

News images: save each as `images/news/<slug>.jpg` (landscape, about 800×600 px). The slugs are: trf2-paper-2026, smbio-2026-uk-ireland, smbionext-2026, nucleic-acids-forum-2026, les-houches-2026, c-trap-launch-2025. Until an image exists, a grey panel shows the item type.

Collaborator photos: save as `images/collaborators/<key>.jpg` (square, about 300×300 px), using these keys: pyne, boulton, bryant, michieletto, toseland, vanhouten, rusling, harris, lumicks (a logo works here). Until a photo exists, their initials show.
