# Moving newton-lab.uk off Squarespace

Goal: host the site free on GitHub Pages and pay only for the domain. Allow about an hour, plus up to a day for DNS changes to take effect.

**Do these steps in order. Don't cancel Squarespace until step 5.**

## 1. Save what you need from Squarespace

- Download every image you want to keep: team photos, research figures and the Molecular Cell cover art (see README.md for filenames).
- In Squarespace, open **Domains > newton-lab.uk > DNS** and take a screenshot of every record. Pay particular attention to MX or TXT records, which are used for email or verification. Your lab email is on sheffield.ac.uk, so there probably aren't any. Keep any you find.

## 2. Put the site on GitHub Pages (free)

1. Create a free account at https://github.com, or use the one you already have.
2. Click **New repository**. Name it `newton-lab-website`, set it to **Public**, then click Create.
3. Click **uploading an existing file** and drag in *everything inside* this folder, including the `assets`, `images`, `research` and other subfolders, plus `CNAME` and `.nojekyll`. Click **Commit changes**.
   - Tip: hidden files like `.nojekyll` may not show in Finder or Explorer. If it's missing, create it in GitHub with **Add file > Create new file**, named `.nojekyll`, with no content.
4. Go to **Settings > Pages**. Under *Build and deployment*, choose **Deploy from a branch**, branch `main`, folder `/ (root)`, then click Save.
5. On the same page, under **Custom domain**, enter `www.newton-lab.uk` and click Save. Leave this tab open.

## 3. Point the domain at GitHub (in Squarespace Domains)

In Squarespace, open **Domains > newton-lab.uk > DNS**:

1. Delete the **Squarespace Defaults** records. Keep any email or verification records you noted in step 1.
2. Add these **Custom records**:

| Host | Type | Data |
|---|---|---|
| @ | A | 185.199.108.153 |
| @ | A | 185.199.109.153 |
| @ | A | 185.199.110.153 |
| @ | A | 185.199.111.153 |
| www | CNAME | YOUR-GITHUB-USERNAME.github.io |

3. Wait. This usually takes minutes, sometimes a few hours. Then return to GitHub **Settings > Pages**. Once the DNS check passes, tick **Enforce HTTPS**.

Both `newton-lab.uk` and `www.newton-lab.uk` will then load the new site over HTTPS.

## 4. Tell Google (this is what actually moves you up the results)

1. Go to https://search.google.com/search-console and add the property `newton-lab.uk` as a **Domain** property. It will give you a TXT record to add in Squarespace DNS, which proves you own the domain.
2. Under **Sitemaps**, submit `https://www.newton-lab.uk/sitemap.xml`.
3. Under **URL inspection**, enter the homepage and click **Request indexing**. Repeat for each page.
4. Do the same at https://www.bing.com/webmasters (it can import from Google in one click). Bing also feeds DuckDuckGo and ChatGPT search.

## 5. Cancel the Squarespace website plan, not the domain

Once the new site is loading at www.newton-lab.uk:

- **Settings > Billing > Website subscription > Cancel**. Cancelling the website plan doesn't cancel the domain, which renews separately.
- Check that **auto-renew is ON for the domain**, so you don't lose it.

### Optional: move the domain somewhere cheaper

Squarespace's domain renewal is fine to keep. If you'd rather pay less, you can transfer it later to an at-cost registrar such as Cloudflare Registrar or Porkbun. `.uk` domains move using Nominet's IPS tag, and the new registrar will tell you which tag to set. Re-create the DNS records from step 3 at the new registrar before you switch.

## 6. Things that help ranking that only you can do

- **Get links from trusted sites.** This matters most. Ask for the website link to be added to your University staff profile (sheffield.ac.uk), the Single Molecules @ Sheffield page, your ORCID, Google Scholar profile (homepage field), LinkedIn and Bluesky/X bios, and the School of Biosciences research group listings.
- **Use the same name everywhere**: "Newton Lab, University of Sheffield".
- **Keep it fresh.** Add new papers, people and studentships when they happen. An updated site gets recrawled more often.
- **Check your job title.** The site says "Group leader" on the team page and "Research Fellow" in the hidden search data (taken from your University profile). If your title has changed, search `Research Fellow` in `index.html` and `publications/index.html` and update it.
