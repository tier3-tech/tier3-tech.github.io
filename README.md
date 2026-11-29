# tier3-tech.github.io

Tier Three written walkthroughs, one per video. Static site, no build step.

## Layout
- `/index.html`: homepage, posts grouped by topic (one `<section class="topic">` per topic).
- `/<topic>/<descriptive-slug>/index.html`: one post per page. No episode numbers.
- `/t3-logo.png`, `/t3-banner.png`, `/t3-stamp.png`: shared branding. Use absolute paths (`/t3-logo.png`).

## Add a new post
1. Copy `postgres/no-pg-hba-conf-entry-for-host/index.html` to `<topic>/<new-slug>/index.html` and replace the content. Keep the header (logo + amber brand), favicon links, video link, channel link, TICKET CLOSED stamp at the end of the post (before Sources), and the footer banner.
2. Update `<title>`, description, og tags and canonical URL.
3. On the homepage add an `<li>` under the topic's `<ul class="posts">`. For a new topic, copy a `<section class="topic">` block (give it an `id`) at the `NEW-TOPIC-HERE` comment.
4. Commit and push to `main`. Pages publishes in about a minute.

Rules: dark style, English only, no personal details, mobile friendly.
