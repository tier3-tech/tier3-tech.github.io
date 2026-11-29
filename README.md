# tier3-tech.github.io

Tier Three written walkthroughs, one per video. Static site, no build step.

## Layout
- `/index.html`: homepage; each topic heading links to its topic landing page.
- `/<topic>/index.html`: a topic index listing that topic's posts, linked back to the home page.
- `/<topic>/<descriptive-slug>/index.html`: one post per page. Each post links to both the blog home and topic page.
- `/sitemap.xml` lists the homepage, topic pages and post pages. `/robots.txt` allows crawling and points to the sitemap.
- `/t3-logo.png`, `/t3-banner.png`, `/t3-stamp.png`: shared branding. Use absolute paths.

## Add a new post
1. Create `/<topic>/<new-slug>/index.html` by copying an existing post and replacing the content. Keep the header, amber brand, responsive style, video link/embed, channel link, TICKET CLOSED stamp before Sources, footer banner, plus visible links to the blog home and topic page.
2. Give every page its own title, meta description, canonical URL, Open Graph tags (title, description, type, URL, image) and Twitter card tags (card, title, description, image). Keep URLs absolute and canonical.
3. Add valid JSON-LD: Article for the written post, and VideoObject for its companion video with name, description, thumbnailUrl, uploadDate, embedUrl and contentUrl. Use the privacy-enhanced `youtube-nocookie.com` iframe. Confirm structured data matches visible content.
4. Add the post card to its topic page. For a new topic, create `/<topic>/index.html` with the same branding, unique metadata, canonical, social tags and a list of posts; include a link to the homepage.
5. On `index.html`, link the topic heading to `/<topic>/`. Add unique home metadata.
6. Add every canonical page URL to `sitemap.xml`; keep `robots.txt` crawlable and ensure its Sitemap line points to `https://tier3-tech.github.io/sitemap.xml`.
7. Commit and push to `main`, then verify each URL serves the expected page and check the deployed HTML/structured data.

## Search Console
After deploying, add `https://tier3-tech.github.io/` in Google Search Console using the HTML meta-tag verification method. Put the exact provided verification meta tag in the homepage `<head>`, redeploy, click Verify, then submit `https://tier3-tech.github.io/sitemap.xml`. Indexing can take days to weeks; this does not guarantee ranking.

Rules: dark style, English only, no personal details, mobile friendly.
