# JANGMI — Platform Requirements & Launch Checklist

**Product promise:** Same movie. Same voices. Every language.

This document is the product-wide checklist for JANGMI. It covers the viewer and creator experience, UI/UX, security, privacy, legal responsibilities, age-appropriate access, operations, and launch readiness. It is a planning baseline, not legal advice or a claim that these systems are already implemented.

## 1. Product scope and principles

- Serve both everyday viewers and creators who have rights to localize their videos.
- Make watching a dubbed title simple; advanced editing remains optional.
- Preserve original video frames by default.
- Replace spoken dialogue while preserving music, effects, ambience, and other non-dialogue audio as faithfully as technically possible.
- Preserve recognizable speaker identity only with appropriate rights and consent; provide authorized alternatives.
- Do not bypass DRM or download, modify, or rehost protected streams without permission.
- Clearly distinguish implemented features, previews, and planned features.
- No paid service or infrastructure commitment without founder approval.

## 2. UI/UX and accessibility

- Mobile-first responsive layouts for phones, tablets, and desktop.
- Consistent visual design system: typography, spacing, colors, buttons, cards, forms, icons, and focus states.
- Clear navigation, search, filters, categories, title details, language selection, and account menus.
- Helpful onboarding, empty states, skeleton/loading states, progress indicators, and clear success/error feedback.
- Fast pages: optimized images, lazy loading, sensible caching, and minimal unnecessary animation.
- Respect reduced-motion settings; animations must not obstruct controls or content.
- Accessible contrast, semantic headings, labels, alt text, keyboard navigation, visible focus, and screen-reader support.
- Helpful form validation and password guidance before submission.
- Clear help/contact routes and a footer with applicable legal and policy links.
- Do not display fake catalogue items, fake processing progress, nonfunctional controls, or misleading playback/download actions.

## 3. Accounts, profiles, and age-appropriate access

- Secure registration, email verification, login, logout, password reset, and account recovery.
- Optional multi-factor authentication and secure account/session management.
- Separate account identity from viewing profiles where useful; support profile switching without exposing account credentials.
- Collect only age and identity information genuinely needed for safety and legal compliance.
- Establish a content-rating system for titles and regions, with age-appropriate profile restrictions.
- Prevent restricted titles from playing on profiles that are not eligible.
- Provide parental controls and child/teen profiles where the product and applicable law require them.
- Do not rely on a self-declared birth date alone where stronger age assurance is legally required.
- Use privacy-conscious age assurance; avoid collecting identity documents or biometric data unless necessary, lawful, proportionate, and protected.
- Define whether JANGMI permits explicit adult material separately from carrying films with an 18+ classification. Do not assume these are the same category.
- Provide reporting, blocking, and review processes for abusive accounts and content.

## 4. Security engineering

- HTTPS everywhere; secure configuration for domains and subdomains.
- Server-side authorization checks on every private resource and operation.
- Passwords hashed using a modern password-hashing algorithm such as Argon2id or bcrypt.
- Session cookies configured with Secure, HttpOnly, and appropriate SameSite settings.
- Rate limits and abuse detection for login, password reset, registration, uploads, and APIs.
- Validate inputs on the server; use parameterized database queries and context-aware output encoding.
- Defend against common risks including injection, XSS, CSRF, SSRF, broken access control, and insecure direct object references.
- Upload controls: allowlisted file types, size/duration limits, content inspection, safe storage, and malware scanning where feasible.
- Store uploads outside executable web roots; use private object storage and short-lived signed access URLs.
- Keep API keys, credentials, signing secrets, and database URLs out of frontend code and Git history.
- Separate development, staging, and production secrets and environments.
- Least-privilege access for staff, services, and background workers.
- Dependency updates, vulnerability alerts, security logging, and an incident response plan.
- Protect voice models and voice profiles against unauthorized access, impersonation, and misuse.
- Never expose private project files or one user's media to another user.

## 5. Privacy and data governance

- Publish an accurate privacy notice before collecting personal data.
- Explain what is collected, why, retention periods, processors, transfers, and user rights.
- Collect the minimum data needed; set retention and deletion schedules for uploads, generated audio, transcripts, and account data.
- Provide account access, correction, export, and deletion workflows as applicable.
- Obtain valid consent where required; record consent and withdrawal for voice likeness and other sensitive permissions.
- Explain analytics and cookie use; provide consent controls where applicable law requires them.
- Maintain processor/vendor agreements and assess third-party data handling.
- Protect children's personal data and implement verifiable parental consent where required by applicable law.
- Keep privacy and security controls consistent with the laws applicable to each launch market.

## 6. Copyright, voice rights, and content safety

- Accept only content the user owns, licenses, or is otherwise authorized to process.
- Obtain appropriate distribution and dubbing rights before offering a licensed streaming catalogue.
- Provide a copyright complaint/takedown channel and a repeat-infringer process where applicable.
- Maintain records of content authorization and voice permissions.
- Require explicit authorization before cloning or reproducing a recognizable person's voice.
- Prohibit non-consensual impersonation, deceptive voice use, harassment, and illegal content.
- Provide reporting, review, appeals, and documented enforcement procedures.
- Define content ratings, prohibited content, geographic restrictions, and moderation standards.
- Publish Terms of Service, Privacy Policy, Copyright/Content Policy, Voice Consent Policy, and Community/Safety rules before public launch.
- Obtain qualified legal review for India and each additional market before launch; policies must match actual product behavior.

## 7. Reliability and operations

- Transactional email for verification, password resets, and security alerts.
- Centralized application errors and service health monitoring.
- Database backups, restore testing, and documented recovery objectives.
- Background job queues for long-running video/audio processing.
- Job status, retries, cancellation, timeout handling, and clear failure messages.
- Storage lifecycle rules and bandwidth controls for large media.
- Performance testing on low-end Android devices and slower networks.
- Accessibility testing and security testing before public release.
- Support/contact workflow and incident response ownership.
- Document deployment, rollback, backup restoration, and emergency access procedures.

## 8. Search, discovery, and playback

- Search by title, genre, language, availability, and relevant metadata.
- Clear title detail pages with synopsis, artwork, language tracks, content rating, and availability.
- Only show catalogue content that JANGMI is authorized to offer in the viewer's region.
- Playback controls, captions/subtitles where available, audio-language switching, and playback error recovery.
- Resume watching and watch history only with appropriate privacy controls.
- Do not imply that an external streaming link can be modified or dubbed inside JANGMI without authorization and technical access.

## 9. Payments and subscriptions — later phase

- Do not collect payments until pricing, refund rules, tax handling, and legal obligations are reviewed.
- Use a payment provider whose terms permit the actual content and business model.
- Never store raw card details; use a compliant payment processor.
- Show clear prices, renewal terms, cancellation, invoices/receipts, and refund/support information.
- Add fraud controls and payment-webhook verification.
- Do not assume providers permit explicit adult content; check provider policies before choosing one.

## 10. Launch gates

A public launch must not happen until the relevant items below are complete:

1. Real authentication and authorization; no demo-only security.
2. Privacy notice, Terms, copyright process, voice consent, and content rules reviewed by qualified counsel.
3. Age-rating and parental-control behavior tested for the selected launch markets.
4. Upload, storage, and media access controls security-tested.
5. Backup restoration, monitoring, and incident response tested.
6. Accessibility, mobile performance, and failure-state testing completed.
7. Rights to every catalogue title and voice use documented.
8. Pricing and payment provider compliance reviewed before enabling checkout.

## 11. Delivery order

- Phase A: responsive interface, navigation, discovery prototypes, design system, and accessibility basics.
- Phase B: backend foundation, database, authentication, authorization, and secure project storage.
- Phase C: authorized short-clip dubbing prototype and measurable quality/cost tests.
- Phase D: privacy, age-aware profiles, moderation, copyright/voice consent workflows, and operational safeguards.
- Phase E: licensed catalogue, playback, and distribution agreements.
- Phase F: payments, subscriptions, scale, and broader market launches after legal and security review.

## 12. Budget and repository discipline

- Keep the repository for source code and documentation, not uploaded movies, generated audio, model weights, database dumps, or secrets.
- Use GitHub Actions only when needed; avoid unnecessary workflows and monitor included usage.
- Keep hosting, media storage, databases, email, and processing compute as separate choices from GitHub.
- Prefer free development tools and local/static testing where practical.
- Get explicit founder approval before enabling paid tiers, paid APIs, or infrastructure.
