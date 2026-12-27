# JANGMI SEO Strategy & Implementation Plan

**Status:** Foundation requirements documented; initial metadata applied. SEO performance and indexing are not yet verified because the production domain and deployment are not configured.

## Goals

Help viewers, creators, studios, and rights holders discover JANGMI through useful, accurate search results. SEO must describe only capabilities and content that actually exist.

## 1. Technical SEO foundation

- Use semantic HTML, one clear primary heading per page, descriptive page titles, useful meta descriptions, descriptive internal link text, and readable URLs.
- Keep public pages mobile-first, fast, accessible, and renderable by search engines.
- Add canonical URLs only after the production domain and preferred URL format are confirmed.
- Publish a valid XML sitemap containing only canonical, public, indexable URLs once the production domain and route structure are fixed.
- Configure robots.txt for crawl guidance; do not use robots.txt as a substitute for noindex or access control.
- Use HTTPS, stable redirects, correct 404/410 responses, and avoid duplicate URL variants.
- Add structured data only where the page visibly contains the matching information and the markup follows search engine guidelines.
- Add Open Graph and social-card metadata to important public pages.

## 2. Indexing and privacy rules

- Public marketing, product, help, and genuinely useful editorial pages may be indexable.
- Account, profile, billing, private project, upload, transcript, generated-media, admin, and personalized pages must not be publicly indexed and must be protected by server-side authentication/authorization.
- Search results, filters, sort parameters, and empty query states should not create thousands of thin or duplicate indexable URLs.
- Fictional catalogue cards and concept-only content must not be presented to search engines as real films or a licensed catalogue. The current `browse.html` concept preview is therefore marked `noindex,follow` until it contains real, authorized catalogue entries and useful public title pages.
- Never expose private data through metadata, structured data, sitemaps, page source, or public media URLs.

## 3. On-page and content SEO

- Build original, helpful pages for JANGMI Watch, Live Dub, Studio, supported languages, creator workflows, rights/voice safeguards, and FAQs as those capabilities become real.
- Use natural language and audience vocabulary; avoid keyword stuffing, doorway pages, copied descriptions, and unsupported feature claims.
- Create individual movie/series pages only for titles JANGMI is authorized to promote and distribute, with accurate synopsis, credits, genres, language availability, ratings, and territory availability.
- Use descriptive image filenames and useful alt text; optimize image dimensions and formats.
- Add breadcrumbs and contextual internal links as the public site grows.

## 4. International SEO

- Give each genuinely localized page a stable URL.
- Use the correct HTML language and, where appropriate, reciprocal hreflang annotations for equivalent language/region versions.
- Do not automatically redirect crawlers or users based only on inferred location or browser language.
- Translate page content naturally; do not publish machine-translated doorway pages.

## 5. Structured data

Potential types, only when eligible and accurate:
- Organization and WebSite for the verified public brand/domain.
- BreadcrumbList for navigable page hierarchies.
- Movie or TVSeries for real, authorized title detail pages where all marked-up facts are visible and accurate.
- VideoObject only when JANGMI actually hosts or provides a valid video experience and the required metadata is available.

Structured data does not guarantee enhanced search appearance. Never mark up fictional titles as real catalogue content, invent ratings/reviews, or mark up unavailable features.

## 6. Measurement

After deployment:
- Verify the domain in Google Search Console and Bing Webmaster Tools.
- Submit the production sitemap.
- Inspect important URLs and monitor indexing, crawl errors, Core Web Vitals, mobile usability, and search queries.
- Track organic landing pages and meaningful actions with privacy-conscious analytics and appropriate consent.
- Review titles, descriptions, broken links, redirects, and content accuracy regularly.

## 7. Delivery phases

1. **Now:** page metadata, semantic structure, honest claims, safe indexation defaults, and this SEO plan.
2. **After domain selection:** canonical URLs, robots.txt sitemap reference, XML sitemap, redirects, HTTPS and webmaster verification.
3. **As product pages become real:** crawlable product/help pages, internal linking, breadcrumbs, and suitable structured data.
4. **When licensed catalogue launches:** indexable title pages limited to authorized territories and real availability.
5. **As languages launch:** localized URLs and hreflang.
6. **Ongoing:** performance, content quality, indexing and analytics reviews.

## Current implementation notes

- `index.html` is the public brand/marketing page and can be indexed.
- `browse.html` is a fictional concept preview, not a real catalogue; it is marked noindex until replaced with genuine, authorized public content.
- The production domain is not yet confirmed, so canonical URLs, absolute sitemap entries, Organization/WebSite URLs, and Search Console verification are intentionally deferred.
- SEO setup improves discoverability eligibility; it cannot guarantee rankings or indexing.
