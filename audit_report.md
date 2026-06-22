# UrbanEstate AI — Senior Engineering Audit Report

**Project:** UrbanEstate AI (Flask real-estate SaaS)  
**Audit date:** June 22, 2026  
**Scope:** Full codebase review — backend, frontend templates, config, seed data, documentation  
**Method:** Static analysis, route/template cross-reference, dependency and architecture review  
**Constraint:** Audit only — no fixes applied

---

## Executive Summary

UrbanEstate AI is a feature-rich Flask prototype with ~119 routes, 76 Jinja2 templates, and broad surface area (role dashboards, finance tools, AI advisors, blog CMS, PDF reports). The README and marketing copy describe a production-grade AI/ML platform; the implementation is largely **rule-based mock logic**, **placeholder endpoints**, and **incomplete wiring** between frontend and backend.

**Overall assessment:** Strong portfolio breadth and UI ambition; **not production-ready**. Critical blockers include broken API routes, duplicate route definitions, missing templates, authorization bugs, and stub PDF/AI implementations that fail silently or at runtime.

| Severity | Count (approx.) |
|----------|-----------------|
| Critical | 14 |
| High     | 22 |
| Medium   | 24 |
| Low      | 18 |

---

## 1. Broken Features

### Critical

| ID | Issue | Location | Impact |
|----|-------|----------|--------|
| B-01 | **`/favorites/toggle/<id>` is a stub** — always returns `is_favorited: true`, database code is commented out | `backend/routes.py` ~2091–2123 | Heart button on property list never actually toggles favorites |
| B-02 | **`/api/search` and `/api/map-properties` crash** — reference `p.address`; model field is `full_address` | `backend/routes.py` ~1630–1659 | Search autocomplete and map API return 500 |
| B-03 | **Admin user toggle API broken** — uses `user.active` / assigns `user.active`; model field is `is_active` | `backend/routes.py` ~1741–1763 | Toggle user status in admin panel fails |
| B-04 | **Admin role-change API path mismatch** — frontend calls `/api/admin/user/{id}/change-role`; backend exposes `/role` | `frontend/templates/admin/users.html` vs `backend/routes.py` | Change-role modal always fails (404) |
| B-05 | **Missing admin inquiry APIs** — frontend calls `/api/admin/inquiry/*`, `/api/admin/inquiries/export`; none exist | `frontend/templates/admin/inquiries.html` | Admin inquiry modals, reply, status, export non-functional |
| B-06 | **Missing user profile APIs** — `/api/user/export-data`, `/api/user/deactivate`, `/api/user/delete` referenced but not implemented | `frontend/templates/auth/profile.html` | Account export/deactivate/delete buttons fail |
| B-07 | **Forgot password route renders missing template** `auth/forgot_password.html` | `backend/auth.py` ~101–103 | `/auth/forgot-password` → TemplateNotFound |
| B-08 | **Duplicate `/analytics` route** — second handler (line ~3192) overwrites first; renders missing `analytics.html` instead of `analytics/dashboard.html` | `backend/routes.py` ~112, ~3192 | Analytics nav link broken for all users |
| B-09 | **PDF generation stubs return empty bytes** — `generate_pdf_report()` and `generate_module_report()` return `b""` | `backend/utils.py` ~535–539 | Report downloads are blank/corrupt |
| B-10 | **`generate_property_pdf` imported but does not exist** | `backend/routes.py` ~2500 | `/pdf/property/<id>` crashes with NameError |

### High

| ID | Issue | Location | Impact |
|----|-------|----------|--------|
| B-11 | **Inquiry view/respond/close authorization uses lowercase roles** `"admin"`, `"agent"`; DB stores `"Admin"`, `"Agent"` | `backend/routes.py` ~742–813 | Agents/admins always get "Unauthorized" on inquiry actions |
| B-12 | **Inquiry status update case mismatch** — forms send `responded`/`closed`; valid values are `Responded`/`Closed` | `manage_inquiries.html` + `routes.py` ~714 | Status update buttons show "Invalid status" |
| B-13 | **`edit_property` missing `@login_required`** — calls `user.is_admin()` when `user` may be `None` | `backend/routes.py` ~1490 | Unauthenticated access causes AttributeError |
| B-14 | **Property images never wired to templates** — list/detail use `property.image_url`; route never sets it; seed paths point to non-existent JPGs | Templates + `seed_data.py` | All listings show Unsplash placeholders |
| B-15 | **Duplicate PDF routes overwrite property-specific handlers** — session-based `/pdf/interior`, `/pdf/development`, `/pdf/finance`, `/pdf/compare` registered twice; later definitions win | `backend/routes.py` ~2491–2767 | Property-specific PDF URLs may hit wrong handler |
| B-16 | **`generate_interior_pdf` / `generate_development_pdf` imported but not defined** in `utils.py` | `backend/routes.py` ~2695–2720 | Session PDF routes crash |
| B-17 | **Admin inquiries page uses wrong template** — route renders `agent/inquiries.html`, not `admin/inquiries.html` | `backend/routes.py` ~1580–1587 | Admin inquiry UI missing features; dedicated admin template unused |
| B-18 | **`LeadInquiry` / `LeadMessage` models unused in routes** — lead system uses `Inquiry` only | `backend/models.py` vs `routes.py` | Lead conversation architecture incomplete; seed data for leads may not surface in UI |
| B-19 | **Login failure gives no feedback** — failed credentials re-render login with no flash message | `backend/auth.py` ~74–99 | Users cannot tell why login failed |
| B-20 | **`Property.to_dict()` references `main_image`, `image_gallery`** — not model attributes | `backend/models.py` ~213–214 | Serialization crashes if `to_dict()` is called |

### Medium

| ID | Issue | Location | Impact |
|----|-------|----------|--------|
| B-21 | **Duplicate `/localities` route** — second definition (`localities_list`) overwrites login-protected city aggregation view | `backend/routes.py` ~1313, ~1845 | Nav "Localities" behavior inconsistent |
| B-22 | **`dashboard/default.html` missing** — fallback for unknown roles | `backend/routes.py` ~572 | Edge-case role crashes |
| B-23 | **Templates reference `property.address`** — field is `full_address` | `seller.html`, `edit.html`, `main.js`, etc. | Blank address lines in UI |
| B-24 | **Profile form references `user.address`** — not on User model | `auth/profile.html` | Address field never persists |
| B-25 | **`admin/inquiries.html` expects `inquiry.user`** — Inquiry model relationship is `buyer`, not `user` | `admin/inquiries.html` | Template would crash if ever rendered |
| B-26 | **Property detail overwrites DB-backed facilities with hardcoded dict** | `backend/routes.py` ~1032, ~1132–1146 | Facility query results discarded |
| B-27 | **Root `seed_data.py` imports `db` from `app`** — `app.py` does not export `db` | `seed_data.py` line 15 | Root seed script likely fails; confuses which seed to run |
| B-28 | **CSRF tokens referenced in JS but never rendered** | `profile.html`, `admin/inquiries.html`, `reports/list.html` | AJAX actions fail or send invalid tokens |
| B-29 | **`main.js` inquiry helper posts JSON** to `/property/inquire/<id>` — route expects form fields | `main.js` ~322 vs `routes.py` ~934 | JS inquiry path broken if used |
| B-30 | **Unused/orphan templates** — `buyer_new.html`, `affordability_temp.html`, `investment_temp.html`, `properties/compare.html` | `frontend/templates/` | Dead code; suggests incomplete migrations |

### Low

| ID | Issue | Location | Impact |
|----|-------|----------|--------|
| B-31 | **Terms/Privacy links are `href="#"`** | `auth/register.html` | Non-functional legal links |
| B-32 | **README DB name mismatch** — docs say `urbanestate.db`, config uses `estate.db` | `README.md`, `config.py` | Setup confusion |
| B-33 | **Flask-Login installed and UserMixin used but never integrated** | `models.py`, `requirements.txt` | Dead dependency pattern |

---

## 2. Runtime Errors

### Critical

| ID | Error | Trigger | Location |
|----|-------|---------|----------|
| R-01 | `AttributeError: 'Property' object has no attribute 'address'` | Call `/api/search?q=mumbai` or `/api/map-properties` | `routes.py` ~1644, ~1657 |
| R-02 | `AttributeError: 'User' object has no attribute 'active'` | Admin toggles user status via API | `routes.py` ~1751, ~1760 |
| R-03 | `TemplateNotFound: auth/forgot_password.html` | Visit `/auth/forgot-password` | `auth.py` ~103 |
| R-04 | `TemplateNotFound: analytics.html` | Visit `/analytics` (overwritten route) | `routes.py` ~3196 |
| R-05 | `NameError: generate_property_pdf` | Visit `/pdf/property/<id>` | `routes.py` ~2500 |
| R-06 | `NameError: generate_interior_pdf` / `generate_development_pdf` | Session PDF routes after duplicate overwrite | `routes.py` ~2695+ |
| R-07 | `AttributeError: 'NoneType' has no attribute 'is_admin'` | Unauthenticated `/dashboard/edit-property/<id>` | `routes.py` ~1496 |

### High

| ID | Error | Trigger | Location |
|----|-------|---------|----------|
| R-08 | `AttributeError` on `question.lower()` if question is None | POST `/ai-property-advisor/<id>` without question | `routes.py` ~1179 |
| R-09 | `TemplateNotFound: dashboard/default.html` | User with unexpected role hits `/dashboard` | `routes.py` ~572 |
| R-10 | Empty/corrupt PDF download | Any route calling stub `generate_module_report` | `utils.py` ~538 |
| R-11 | `ImportError` running root seed script | `python seed_data.py` from project root | `seed_data.py` ~15 |

### Medium

| ID | Error | Trigger | Location |
|----|-------|---------|----------|
| R-12 | SQLite enum mismatch on invalid `property_type` filter (e.g. "Office") | Filter properties by "Office" in UI | `properties/list.html` vs model enum |
| R-13 | `ValueError` on `int(area)` if area empty | POST interior design form without area | `routes.py` ~2020 |
| R-14 | Jinja undefined variable errors in admin inquiries if wrong template loaded with wrong context | Various admin views | Template/route mismatch |

---

## 3. UI/UX Weaknesses

### High

| ID | Issue | Impact |
|----|-------|--------|
| U-01 | **Entire property marketplace requires login** (`/properties` has `@login_required`) | No public browsing — unusual for real estate; hurts demo and SEO story |
| U-02 | **Logged-in users redirected away from homepage** | Cannot revisit marketing/landing content while authenticated |
| U-03 | **Navbar shows generic "User"** — `session['user_name']` never set on login | Poor personalization |
| U-04 | **All property cards use same Unsplash fallback image** | Listings look identical; undermines trust |
| U-05 | **AI predictions/analytics change on every page load** (random values) | Data appears unreliable; confusing for demos |
| U-06 | **Seller dashboard charts use hardcoded mock data** | Misleading metrics (`inquiry_trend`, `status_counts`) |
| U-07 | **Compare-localities and AI predictions show static hardcoded city stats** | Same numbers every visit; not tied to DB |
| U-08 | **Map search requires login** | Geographic discovery gated unnecessarily |

### Medium

| ID | Issue | Impact |
|----|-------|--------|
| U-09 | **76 templates, ~3200-line monolithic `routes.py`** | Hard to maintain; inconsistent patterns across similar pages |
| U-10 | **Mixed navigation patterns** — some links use `url_for`, others hardcoded paths (`/analytics`, `/facilities`) | Breaks if URL prefix changes |
| U-11 | **Property detail shows duplicate gallery images** (same `image_url` three times) | Weak visual presentation |
| U-12 | **Currency formatting inconsistency** — UI uses ₹; `utils.format_currency` uses `$` | PDF/report currency wrong |
| U-13 | **No loading/error states for many AJAX admin actions** | Silent failures when APIs 404 |
| U-14 | **Mobile nav density** — many dropdown menus in navbar | Cluttered on small screens |
| U-15 | **No pagination feedback on property list** when filters return empty | User may think app is broken |
| U-16 | **Status labels inconsistent** — admin template mentions "Resolved"; model uses "Closed"/"Responded" | Confusing status vocabulary |

### Low

| ID | Issue | Impact |
|----|-------|--------|
| U-17 | **Inter font declared in layout; CSS imports Poppins** | Minor typography inconsistency |
| U-18 | **Hero shows Login + Register even when "Explore Platform" already links to login** | Redundant CTAs |
| U-19 | **Temp templates (`*_temp.html`) left in tree** | Signals unfinished work to reviewers |

---

## 4. Security Risks

### Critical

| ID | Risk | Location | Impact |
|----|------|----------|--------|
| S-01 | **Hardcoded SECRET_KEY** — `'urbanestate-ai-secret-key-2024'` in config; overridden again in `app.py` as `"urbanestate_secret_key"` | `config.py`, `app.py` ~24 | Session forgery / cookie tampering in any deployed instance |
| S-02 | **Debug mode on `0.0.0.0:5000`** | `app.py` ~51 | Werkzeug debugger exposure if run as documented |
| S-03 | **Default seed credentials in repo** — `admin@urbanestate.ai` / `admin123` (and all roles) | `backend/seed_data.py`, README | Trivial admin access if seed data used in demo/deploy |
| S-04 | **Open registration with self-selected privileged roles** — Seller, Agent, Investor selectable; no Admin in UI but no server-side role whitelist | `auth/register.html`, `auth.py` | Anyone can register as Agent/Seller |

### High

| ID | Risk | Location | Impact |
|----|------|----------|--------|
| S-05 | **No CSRF protection** on any form or POST route | Entire app | Cross-site request forgery on state-changing actions |
| S-06 | **Admin dashboard lacks `@role_required('Admin')`** — any authenticated user can access `/dashboard/admin` | `routes.py` ~38 | Horizontal privilege escalation |
| S-07 | **Role dashboards lack role checks** — seller/agent/investor/buyer dashboards only use `@login_required` | `routes.py` | Any user can view other role dashboards |
| S-08 | **Blog CMS, feedback list, contact list — login only, not Admin** | `routes.py` ~2863+, ~3042+, ~3092+ | Any user can manage blog/delete feedback/contacts |
| S-09 | **Agent leads endpoint returns ALL inquiries** — no filter by agent ownership | `routes.py` ~855 | Data leak across agents |
| S-10 | **File upload without type validation** in `add_property` — `secure_filename` only; `utils.allowed_file` unused | `routes.py` ~1448–1476 | Malicious file upload risk |
| S-11 | **Upload path inconsistency** — config absolute path vs `app.py`/`routes.py` relative `static/uploads/properties` | `config.py`, `app.py`, `routes.py` | Files saved outside intended dir or wrong static serving |
| S-12 | **No rate limiting** on login, register, contact, inquiry endpoints | Auth/public forms | Brute force / spam |

### Medium

| ID | Risk | Location | Impact |
|----|------|----------|--------|
| S-13 | **Password minimum 6 characters** | `auth.py` | Weak password policy |
| S-14 | **No email verification** on registration | `auth.py` | Fake account creation |
| S-15 | **Forgot password page exists without implementation** | `auth.py` | False sense of account recovery |
| S-16 | **Session fixation partial mitigation only** — `session.clear()` on login but no rotation token | `auth.py` | Residual session attack surface |
| S-17 | **SQL injection low risk** (SQLAlchemy ORM) but **ILIKE with raw `%search%`** from user input | Multiple routes | Pattern abuse / DoS on SQLite |
| S-18 | **No `.gitignore` at project root** — only inside `venv/` | Project root | Risk of committing `venv/`, `database/`, uploads, secrets |
| S-19 | **`ai_property_advisor` has no auth** | `routes.py` ~1171 | Unauthenticated API abuse |

### Low

| ID | Risk | Location | Impact |
|----|------|----------|--------|
| S-20 | **Flask-Bcrypt in requirements but Werkzeug hashing used** | `requirements.txt`, `models.py` | Unnecessary dependency; doc mismatch |
| S-21 | **External CDN dependencies without SRI** (Bootstrap, Leaflet, Font Awesome) | `layout.html` | Supply-chain risk |

---

## 5. Performance Issues

### High

| ID | Issue | Location | Impact |
|----|-------|----------|--------|
| P-01 | **Admin dashboard runs 21+ COUNT queries in loop** for 7-day chart (`User.query.filter(...)` per day × 3 metrics) | `routes.py` ~66–70 | Slow admin load as data grows |
| P-02 | **`Property.query.all()` on analytics** — loads entire table into Python | `routes.py` ~116 | Memory/CPU scales poorly |
| P-03 | **Map search loads all properties** then filters client-side | `routes.py` ~1716 | Large payloads to browser |
| P-04 | **No database indexes** beyond primary keys on filtered columns (`city`, `status`, `listed_by_user_id`, `email`) | `models.py` | Full table scans on common queries |

### Medium

| ID | Issue | Location | Impact |
|----|-------|----------|--------|
| P-05 | **N+1 queries** — dashboards fetch related data in loops without eager loading | Multiple dashboard routes | Extra DB round-trips |
| P-06 | **Heavy ML stack installed but unused** — pandas, numpy, scikit-learn, scipy, matplotlib (~200MB+ venv) | `requirements.txt` | Slow installs; deployment bloat |
| P-07 | **SQLite in default config** — single-writer, not ideal for concurrent SaaS | `config.py` | Concurrency bottleneck under load |
| P-08 | **No caching** for locality/facility/AI prediction data | Various routes | Repeated identical computation |
| P-09 | **Image uploads saved without resize** in routes (resize helper exists in utils but unused) | `routes.py` add_property | Large static assets |

### Low

| ID | Issue | Location | Impact |
|----|-------|----------|--------|
| P-10 | **Duplicate route registration** at import time | `routes.py` | Minor startup overhead; maintenance confusion |
| P-11 | **Chart.js + Leaflet + Bootstrap loaded globally** via layout | `layout.html` | Over-fetch on pages that don't need maps/charts |

---

## 6. Missing Functionality

### Critical (documented or UI-promised but absent)

| ID | Feature | Evidence |
|----|---------|----------|
| M-01 | **ML price prediction** | README, `ai_models/README.md`; no sklearn usage in app code |
| M-02 | **scikit-learn recommendation engine** | README; buyer dashboard uses simple SQL filters only |
| M-03 | **R analytics integration** | README, `analytics/README.md` — directory empty |
| M-04 | **WordPress CMS sync** | README, `wordpress/README.md`, config placeholders — no implementation |
| M-05 | **Flask-Mail / email notifications** | README, config placeholders — `send_email` in utils is stub |
| M-06 | **Image classification** | README — not implemented |
| M-07 | **Docker / CI / pytest** | README claims; no Dockerfile, docker-compose, or test suite in source |
| M-08 | **Password reset flow** | Route exists, template missing, no email sending |
| M-09 | **Admin inquiry management APIs** | Full UI built; backend missing |
| M-10 | **User data export / account deletion** | Profile UI built; backend missing |

### High

| ID | Feature | Evidence |
|----|---------|----------|
| M-11 | **Working favorites AJAX toggle** | Stub implementation |
| M-12 | **Property image pipeline** — upload, store, serve consistently | Images table populated but not read in list/detail |
| M-13 | **Lead pipeline using `LeadInquiry`/`LeadMessage`** | Models + seed exist; routes use `Inquiry` |
| M-14 | **Property approval workflow** | Admin approve/reject APIs exist but listings go live immediately on create |
| M-15 | **Real geocoding** — Nominatim called from template without User-Agent policy | `detail.html` ~124 |
| M-16 | **LICENSE file** | Referenced in README, not in repo |
| M-17 | **Documentation tree** | `docs/README.md` describes subdirs that don't exist |

### Medium

| ID | Feature | Evidence |
|----|---------|----------|
| M-18 | **Plotly visualization** | README; not used in templates (Chart.js used instead) |
| M-19 | **Flask-Uploads** | README; manual upload handling only |
| M-20 | **User behavior analytics** | README; no tracking implementation |
| M-21 | **Two-way WordPress user sync** | README only |
| M-22 | **Export inquiries/properties** | UI buttons commented out or call missing routes |
| M-23 | **Environment-based configuration** | No `.env.example`; manual README steps |
| M-24 | **API authentication** | JSON endpoints public or session-only without consistent auth |

### Low

| ID | Feature | Evidence |
|----|---------|----------|
| M-25 | **LEAFLET_MAP_API_KEY usage** | Config key defined, never read (OSM tiles used directly) |
| M-26 | **Investor-specific analytics** | Investor dashboard is basic property counts |
| M-27 | **Multi-language / i18n** | Indian market focus but English-only |

---

## 7. Fake or Unrealistic Demo Data

### High

| ID | Issue | Details |
|----|-------|---------|
| D-01 | **AI analytics are randomly generated** | `analytics_engine.py` uses `random.uniform` / `random.choice` for growth, yield, risk, confidence |
| D-02 | **AI property advisor is keyword matching** | Not ML; canned responses in `routes.py` |
| D-03 | **AI predictions page uses hardcoded city rankings** | Static dict in `ai_predictions()` — not computed from DB |
| D-04 | **Compare-localities uses hardcoded prices/growth** | e.g. Bangalore price `40999188` — arbitrary precision, not seeded data |
| D-05 | **Property detail facilities replaced with fake names** | "City Public School", "Apollo Clinic" regardless of city/DB |
| D-06 | **Seed property images don't exist on disk** | Paths like `uploads/properties/property_1_main.jpg` — no actual files |
| D-07 | **Seller dashboard chart data is fabricated** | `[2,5,3,6,4,7,8]` hardcoded |
| D-08 | **Default credentials documented in README/seed** | `admin123`, `buyer123`, etc. — unrealistic for production narrative |

### Medium

| ID | Issue | Details |
|----|-------|---------|
| D-09 | **Two competing seed scripts** — `seed_data.py` (root, ~2700 lines) vs `backend/seed_data.py` (~485 lines) | Unclear which is canonical; different data shapes |
| D-10 | **Interior design budget values** — "Low" = ₹500 total budget | Unrealistic for Indian interior work |
| D-11 | **Price prediction uses fixed 8% growth** | Not data-driven; labeled as AI |
| D-12 | **Seed script references `p.gallery_images`** — field doesn't exist on Property model | Dead cleanup code in `backend/seed_data.py` |
| D-13 | **Feedback on homepage** | Works if seeded; otherwise empty — no realistic ongoing generation |
| D-14 | **Unsplash URLs as property photos** | External dependency; same 2–3 photos recycled |

### Low

| ID | Issue | Details |
|----|-------|---------|
| D-15 | **Generic Western names in older seed** (`John Buyer`, `Sarah Seller`) vs Indian names in root seed | Inconsistent demo narrative |
| D-16 | **Blog posts** | Only present if seed run; CMS otherwise empty |

---

## 8. Portfolio Weaknesses

### High

| ID | Weakness | Recommendation for portfolio presentation |
|----|----------|-------------------------------------------|
| PF-01 | **Overclaim in README vs reality** | Largest credibility risk — ML, R, WordPress, Docker listed but not built |
| PF-02 | **No tests, no CI badge, no demo deployment link** | Reviewers cannot verify quality claims |
| PF-03 | **No architecture diagram in repo** (only implied monolith) | Hard to communicate design decisions |
| PF-04 | **~3200-line single routes file** | Signals tech debt; weak separation of concerns story |
| PF-05 | **Broken admin and API flows visible in UI** | Demo path will hit 404/500 if reviewer clicks admin tools |
| PF-06 | **"AI" branding with random/mock backends** | Experienced reviewers will notice immediately |

### Medium

| ID | Weakness | Notes |
|----|----------|-------|
| PF-07 | **No root `.gitignore` or LICENSE** | Unprofessional repo hygiene |
| PF-08 | **`venv/` present in workspace** | Should never be committed; bloats repo if pushed |
| PF-09 | **Placeholder directories with README only** | `ai_models/`, `analytics/`, `reports/`, `wordpress/`, `docs/` — looks like filler |
| PF-10 | **No `.env.example` or deployment guide that matches code** | Onboarding friction |
| PF-11 | **Inconsistent naming** — UrbanEstate AI vs estate.db vs urbanestate secret keys | Polish issue |
| PF-12 | **Orphan/unused templates** | Suggests incomplete refactors |

### Low

| ID | Weakness | Notes |
|----|----------|-------|
| PF-13 | **No screenshots or GIF demo in README** | Missed marketing opportunity |
| PF-14 | **Version history in README (v1.0–v2.0)** without git tags/releases | Unverifiable changelog |
| PF-15 | **Mixed font choices (Inter in layout, Poppins in CSS)** | Small polish gap |

---

## Priority Matrix (Top 15 Remediation Order)

| Priority | ID | Category | Summary |
|----------|-----|----------|---------|
| 1 | S-01, S-02, S-03 | Security | Secrets, debug bind, default passwords |
| 2 | B-02, B-03, B-04 | Broken | API attribute/path bugs |
| 3 | B-01 | Broken | Favorites toggle stub |
| 4 | B-08, B-07 | Broken | Missing/broken analytics & forgot-password templates |
| 5 | B-09, B-10 | Broken | PDF stubs and missing functions |
| 6 | B-11, S-06, S-07 | Broken/Security | Role checks and case mismatches |
| 7 | B-05, B-06 | Broken | Missing admin/user APIs |
| 8 | S-05 | Security | CSRF protection |
| 9 | B-14 | Broken | Property image pipeline |
| 10 | M-01–M-07 | Missing/Portfolio | Align README with actual scope OR implement |
| 11 | U-01, U-02 | UX | Public property browsing |
| 12 | P-01, P-04 | Performance | Admin chart queries + indexes |
| 13 | D-01–D-05 | Demo data | Label mock AI honestly or replace with real logic |
| 14 | PF-01, PF-05 | Portfolio | Fix demo path before showcasing |
| 15 | — | Architecture | Split `routes.py` into blueprints/modules |

---

## What Works (Positive Findings)

Credit where due — these areas are functional or well-structured:

- **Flask app factory pattern** with separated `auth` blueprint
- **SQLAlchemy models** cover a broad domain (users, properties, inquiries, blog, reports, localities)
- **Role-based dashboard routing** via `/dashboard` redirect hub
- **Finance calculators** (EMI, tax, maintenance, rent-vs-buy) — mostly self-contained templates
- **Blog CMS** — CRUD routes for create/edit/delete/toggle status
- **Contact & feedback forms** — persist to database
- **Bootstrap 5 UI** — consistent visual theme in `style.css`
- **Property CRUD** for sellers/agents — core create flow works (minus images)
- **Session-based property comparison** — compare add/remove/clear pattern present
- **Report builder UI** — substantial template work (`reports/builder.html`, history)
- **Indian market context** — rupee formatting in templates, stamp duty calculator, Indian cities in seed data

---

## Architecture Snapshot

```
Browser (Bootstrap 5, Chart.js, Leaflet, main.js)
    │
    ▼
Flask app (backend/app.py)
    ├── auth_bp  (/auth)        — session auth
    └── main_bp  (~112 routes)  — monolithic routes.py
            ├── models.py       — SQLAlchemy ORM
            ├── utils.py        — PDF (partial/stub), uploads
            └── analytics_engine.py — random mock "AI"
                    │
                    ▼
            SQLite (database/estate.db)
```

**Key structural debt:** Business logic, authorization, API, and rendering are concentrated in one file. Several model tables (`LeadInquiry`, `LeadMessage`) and template directories (`admin/`) are disconnected from active routes.

---

## Audit Methodology Notes

- Cross-referenced all `@main_bp.route` / `@auth_bp.route` decorators against template `url_for`, `fetch()`, and form actions
- Verified model field names against template and API usage
- Identified duplicate route registrations by line-level scan of `routes.py`
- Compared README feature claims against imports and directory contents
- Did not modify application source files (audit deliverable only)

---

## Disclaimer

This audit is based on static code analysis. Runtime verification was attempted; environment output was limited. Findings should be validated with an integration test pass after remediation. **No code changes were made during this audit** except creation of this report.

---

*End of audit report.*
