# Site source

The website's pages are generated from the Python files in this folder. Edit the text here, then rebuild.

| File | What it holds |
|---|---|
| `news.py` | News items (newest first) |
| `profile.py` | Dr Matt Newton's biography, talks, career, funding, review roles |
| `themes.py` | The research area pages and the collaborators list |
| `build.py` | Everything else: home, publications, team, opportunities, page layout and search data |

## Editing on GitHub (no software needed)

1. Open the file above on GitHub and click the pencil icon.
2. Change the text between the quotation marks. Keep the quotation marks, commas and brackets as they are.
3. Click **Commit changes**.

A GitHub Action (`.github/workflows/rebuild.yml`) then rebuilds the pages automatically and the live site updates within about two minutes. You can watch it under the repository's **Actions** tab: a green tick means it worked; a red cross usually means a missing quotation mark or comma in the file you edited.

Do not edit the `.html` files directly: they are regenerated from these files and manual changes would be overwritten.

## Rebuilding on your own computer (optional)

    python3 _source/build.py

This rewrites the HTML pages, `sitemap.xml`, `robots.txt` and `llms.txt` in the repository root.

Styling lives in `assets/style.css`; images in `images/`.
