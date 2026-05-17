---
name: Vermillion Gallery Design System
colors:
  surface: '#fff8f7'
  surface-dim: '#eed4d1'
  surface-bright: '#fff8f7'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#fff0ef'
  surface-container: '#ffe9e6'
  surface-container-high: '#fce2df'
  surface-container-highest: '#f6ddda'
  on-surface: '#261817'
  on-surface-variant: '#59413e'
  inverse-surface: '#3c2d2b'
  inverse-on-surface: '#ffedea'
  outline: '#8d706d'
  outline-variant: '#e1bfbb'
  surface-tint: '#b02c29'
  primary: '#780009'
  on-primary: '#ffffff'
  primary-container: '#9b1c1c'
  on-primary-container: '#ffada4'
  inverse-primary: '#ffb4ac'
  secondary: '#625e59'
  on-secondary: '#ffffff'
  secondary-container: '#e5ded9'
  on-secondary-container: '#66625d'
  tertiary: '#003c5f'
  on-tertiary: '#ffffff'
  tertiary-container: '#005482'
  on-tertiary-container: '#8dc8fc'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ffdad6'
  primary-fixed-dim: '#ffb4ac'
  on-primary-fixed: '#410003'
  on-primary-fixed-variant: '#8e1114'
  secondary-fixed: '#e8e1dc'
  secondary-fixed-dim: '#cbc5c0'
  on-secondary-fixed: '#1e1b18'
  on-secondary-fixed-variant: '#4a4642'
  tertiary-fixed: '#cde5ff'
  tertiary-fixed-dim: '#94ccff'
  on-tertiary-fixed: '#001d32'
  on-tertiary-fixed-variant: '#004b74'
  background: '#fff8f7'
  on-background: '#261817'
  surface-variant: '#f6ddda'
  deep-crimson: '#9B1C1C'
  ivory-white: '#FDF6F0'
  warm-gold: '#C9A84C'
  ink-black: '#1A1A1A'
  shadow-grey: '#4A4A4A'
typography:
  display-lg:
    fontFamily: Libre Caslon Text
    fontSize: 48px
    fontWeight: '700'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Libre Caslon Text
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
  headline-md:
    fontFamily: Libre Caslon Text
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  poem-body:
    fontFamily: Libre Caslon Text
    fontSize: 20px
    fontWeight: '400'
    lineHeight: '1.8'
    letterSpacing: 0.01em
  body-main:
    fontFamily: Work Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  body-sm:
    fontFamily: Work Sans
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.5'
  label-caps:
    fontFamily: Work Sans
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.1em
spacing:
  unit: 4px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 64px
  container-max-width: 1280px
---

**Vermillion Gallery** Product Requirements Document


P R O D U C T R E Q U I R E M E N T S D O C U M E N T
# **Vermillion Gallery**
### _Art & Poetry That Speaks Before You Ask_


Version 1.0 | Final Draft

May 2025
Academic & Commercial Full-Stack Web Project


Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document

## **1. Executive Summary**


Vermillion Gallery is a dual-section web application that reimagines the digital experience of art
and poetry. It combines a curated gallery wall, a poetry showcase, and a serendipitous
discovery mode called Wander — all built with a Python Flask backend, MySQL database, and
a distinctive red-and-white editorial visual identity.


The platform solves a core problem with existing digital gallery sites: they are too organized.
Real museums are memorable because you turn a corner and something unexpected stops
you. Vermillion Gallery replicates that serendipity through the Wander section, cross-section
mood-based pairing, and a full engagement tracking system including views, likes, and timespent data.


_Primary goal: Build a full-stack academic project that is simultaneously commercially viable and_
_aesthetically distinctive — suitable for academic submission and resale on platforms such as_
_Gumroad or CodeCanyon._

## **2. Product Vision**


**2.1 The Problem**

Existing digital art galleries fail visitors in three fundamental ways:


  - They show you what you searched for — not what might move you.

  - They separate art and poetry into unrelated platforms, missing opportunities for crossmedium emotional resonance.

  - They display art as inventory rather than experience — thumbnails on a grid, metadata in
a sidebar, nothing that replicates the feeling of standing in a real gallery.


**2.2 The Solution**

Vermillion Gallery is built around three core principles:


  - Feel first, understand second — artwork and poems are experienced before they are
explained. In Wander mode, the title and meaning fade in only after the piece has already
landed.

  - Mood drives everything — a shared 15-tag vocabulary connects paintings and poems
across sections, enabling automatic pairing and cross-section discovery with no manual
curation required.

  - Every view is data — engagement is tracked at every touchpoint (gallery wall, poetry
section, Wander mode) giving the curator insight into which pieces truly affect people and
how.


**2.3 Product Identity**


Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document

|Attribute|Value|
|---|---|
|**Product Name**|Vermillion Gallery|
|**Tagline**|Art & Poetry That Speaks Before You Ask|
|**Primary Color**|#9B1C1C — Deep Crimson|
|**Secondary Color**|#FDF6F0 — Ivory White|
|**Accent Color**|#C9A84C — Warm Gold|
|**Aesthetic Direction**|Editorial / Magazine — luxury gallery meets literary journal|
|**Typography**|Serif display font for headings + clean body font for descriptions|


## **3. Target Audience**







|Persona|Who They Are|What They Need|
|---|---|---|
|**The Wanderer**|Curious visitor with no specific<br>intent|Surprise and discovery — something to<br>make them stop and feel|
|**The Art Lover**|Knows artists, wants depth and<br>context|The meaning behind each piece, artist<br>biography|
|**The Poetry**<br>**Reader**|Comes for words, stays for visuals|Beautiful reading experience, mood-<br>matched artwork pairings|
|**The Student**|Researching art or literature|Organized content, filtering by era and<br>theme|
|**The Admin /**<br>**Curator**|Site owner managing content|Easy upload, engagement analytics, like<br>and view counts|

## **4. Features & Sections**

**4.1 Navigation**

  - Fixed top navbar with logo, section links (Gallery, Poetry, Wander), and a primary CTA
button — Enter Gallery.

  - Active state highlights current section. Mobile-responsive hamburger menu on small
screens.


**4.2 Hero Banner**

  - Full-width banner with gallery name, tagline, and two CTAs: Enter Gallery and Read
Poetry.

  - Subtle red curtain / frame texture in the background. Animated fade-in on page load.


Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document


**4.3 Section Toggle**

Three-tab toggle switches between the main content sections:


  - The Canvas Wall — the art gallery

  - The Written Wall — the poetry section

  - Wander — the discovery mode


**4.4 Filter Bar**

  - Mood filter chips covering all 15 mood tags (see Appendix).

  - Dropdown filters: Artist/Poet, Era (Classical / Modern / Contemporary), Medium (for art) /
Genre (for poetry).

  - Search bar with live filtering. Filters work identically across Canvas Wall and Written Wall.


**4.5 The Canvas Wall — Art Gallery**


**Painting Card (Grid View)**

  - Artwork thumbnail in a styled frame with mood tag badge, title, artist name.

  - View count and like count displayed as small icons below the frame.

  - Like button — toggles on/off, updates count instantly via AJAX call.

  - Hover effect: frame lifts with shadow, title overlays the image.


**Artwork Detail View (On Click)**

  - Full artwork image, large and centered.

  - Title, artist name, nationality, year, medium, and location.

  - Message / Meaning section — prominently displayed, written in accessible language. This
is the defining feature of the platform.

  - Mood tags, like button with count, Artist Profile link.

  - Paired Poem — automatically selected from the poems table by matching mood tag.
Shown as a teaser with a link to the full poem.


**Artist Profile Page**

  - Artist photo, name, nationality, birth/death years, biography, and famous quote.

  - Grid of all works by this artist available in the gallery.


**4.6 The Written Wall — Poetry Section**


**Poem Card (Grid View)**


Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document


  - First 2-3 lines as a teaser. Poet name, genre tag, mood tag badge.

  - View count and like button with count.


**Full Poem View (On Click)**

  - Complete poem with refined typographic treatment — generous line height, serif font.

  - Poet name and portrait. Meaning / Poet's Note section.

  - Paired Artwork — automatically selected by shared mood tag, shown as a thumbnail with
a link to the artwork detail.


**4.7 Wander Mode**

The most distinctive feature of Vermillion Gallery — a serendipitous discovery experience that
replicates walking through a museum at night with a single spotlight moving from piece to piece.


**How It Works**

  - User enters a dark full-screen experience with no menus or filters.

  - One piece appears — could be a painting or a poem, randomly selected from all content
flagged is_wander = 1.

  - No title or label is shown initially. The piece speaks first.

  - After 3 seconds, the title, artist name, and brief meaning fade in slowly.

  - Two options: Keep Walking (next random piece) or Stay Here (open full detail view).

  - A trail of dots at the bottom shows how many pieces have been wandered past this
session.

  - Every Wander event is logged with seconds_spent — how long the visitor paused before
clicking.


_Design principle: Wander mode should never feel like browsing. It should feel like discovery —_
_unplanned, unhurried, and occasionally breathtaking._


**4.8 Like & Seen System**

  - View (Seen): logged automatically when any card is clicked or a Wander piece appears.
Increments total_views on the content record and inserts a row into content_views with the
source (gallery / poetry / wander).

  - Like: a togglable button on every card and detail view. One like per session per piece
enforced by a database UNIQUE constraint. Increments total_likes on the content record.
Can be unliked — count decrements.

  - Wander Views: tracked separately in wander_log with seconds_spent, which reveals
which pieces create genuine pause — the most honest engagement metric available.

  - All counts are cached on the parent row for fast display. The detail tracking tables exist for
analytics.


Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document


**4.9 About Page**

  - Gallery mission statement and curatorial philosophy.

  - Explanation of the Wander concept. Contact and submission information.

## **5. Content Plan**


**5.1 Initial Artwork Roster**

|Artist|Artwork|Mood Tags|Era|
|---|---|---|---|
|**Banksy**|Girl with Balloon|hope, loss|Contemporary|
|**Banksy**|Flower Thrower|protest, peace|Contemporary|
|**Banksy**|Napalm|war, grief|Contemporary|
|**Frida Kahlo**|The Two Fridas|identity, grief, love|Modern|
|**Frida Kahlo**|The Broken Column|pain, resilience|Modern|
|**Pablo Picasso**|Guernica|war, grief, rage|Modern|
|**Vincent van Gogh**|Starry Night|wonder, hope,<br>melancholy|Classical|
|**Vincent van Gogh**|At Eternity's Gate|grief, pain|Classical|
|**Edvard Munch**|The Scream|rage, pain, wonder|Classical|



**5.2 Initial Poetry Roster**

|Poet|Poem|Mood Tags|Genre|
|---|---|---|---|
|**Maya Angelou**|Still I Rise|resilience, rage, identity|Free Verse|
|**Maya Angelou**|Phenomenal Woman|identity, love, wonder|Free Verse|
|**Rumi**|The Guest House|grief, hope, wonder|Free Verse|
|**Rumi**|Out Beyond Ideas|peace, wonder, love|Free Verse|
|**Khalil Gibran**|On Children|love, freedom, wonder|Free Verse|
|**Langston Hughes**|A Dream Deferred|hope, rage, loss|Free Verse|
|**Emily Dickinson**|Hope is the Thing with<br>Feathers|hope, wonder|Lyric|
|**Pablo Neruda**|Tonight I Can Write|loss, love, melancholy|Free Verse|



Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document


**5.3 Automatic Mood Pairing Logic**

No manual curation table is required. The system automatically pairs artworks and poems using
shared mood tags via MySQL FIND_IN_SET queries:


  - Viewing an artwork: SELECT poem WHERE FIND_IN_SET(first_artwork_tag,
poems.mood_tags) > 0 ORDER BY RAND() LIMIT 1.

  - Viewing a poem: same logic in reverse — finds a matching artwork by shared tag.

  - Wander mode: UNION ALL across artworks and poems WHERE is_wander = 1, ordered
by RAND(), limited to 1.


_Example pairings: Guernica (war, grief, rage) pairs with Still I Rise (resilience, rage, identity). Starry_
_Night (wonder, hope, melancholy) pairs with Hope is the Thing with Feathers (hope, wonder). Flower_
_Thrower (protest, peace) pairs with Out Beyond Ideas (peace, wonder, love)._

## **6. Database Schema**


Six MySQL tables cover all content, artist data, and the full three-layer engagement tracking
system.


**6.1 Table Overview**



|Table|Purpose|Key Fields|
|---|---|---|
|**artists**|All painters and poets (unified<br>table)|id, name, type (painter/poet/both), bio,<br>nationality, photo_url, famous_quote|
|**artworks**|Paintings and visual art|title, artist_id, image_url, meaning,<br>mood_tags, is_wander, total_views,<br>total_likes, wander_views|
|**poems**|Poetry collection|title, poet_id, teaser, full_text, meaning,<br>mood_tags, genre, is_wander, total_views,<br>total_likes, wander_views|
|**content_views**|All view events across all sections|content_type, content_id, source<br>(gallery/poetry/wander), session_id,<br>ip_hash, viewed_at|
|**content_likes**|All like/unlike events|content_type, content_id, session_id —<br>UNIQUE (content_type, content_id,<br>session_id)|
|**wander_log**|Wander-specific session data|content_type, content_id, action<br>(stayed/walked_past), seconds_spent,<br>session_id, viewed_at|


**6.2 Engagement Tracking Design**





Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document


  - Cached counts (total_views, total_likes, wander_views) sit directly on the artworks and
poems rows for fast reads — no JOIN needed to display counts on cards.

  - Detail tracking tables (content_views, content_likes, wander_log) exist for analytics —
which section drove the most views, which pieces get liked vs just seen, dwell time in
Wander.

  - The source field on content_views is the most analytically powerful column — it separates
gallery wall views from Wander views from poetry section views for the same piece.

  - seconds_spent in wander_log is the most honest engagement metric — it is passive and
cannot be gamed.


**6.3 Image Storage**

  - All artwork images downloaded and stored locally in /static/uploads/artworks/.

  - Artist portraits stored in /static/uploads/artists/. Auto-generated thumbnails in
/static/uploads/thumbnails/ using Pillow.

  - Database stores only the filename. Full path constructed in Flask via url_for at render time.

## **7. Tech Stack**



|Layer|Technology|Reason|
|---|---|---|
|**Backend**|Python Flask|Lightweight, matches academic project stack,<br>easy to extend|
|**Database**|MySQL|Relational, FIND_IN_SET natively supports<br>mood tag queries|
|**Frontend**|HTML / CSS / Vanilla JS|No build tools needed, fast page loads,<br>submission ready|
|**Image Processing**|Pillow (Python)|Thumbnail generation on artwork upload|
|**Authentication**|JWT (Admin only)|Secure admin panel without exposing public<br>routes|
|**Session Tracking**|Anonymous browser cookies|No login required for like/view tracking —<br>frictionless UX|
|**AJAX**|Fetch API (native JS)|Like toggle and Wander next piece load<br>without full page refresh|
|**Hosting**|Render / Railway /<br>PythonAnywhere|Free tier supports Flask + MySQL for<br>academic and portfolio projects|

## **8. Flask API Routes**

**8.1 Public Routes**





Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document

|Method|Route|Description|
|---|---|---|
|GET|**/**|Homepage — hero banner and section previews|
|GET|**/gallery**|Canvas Wall — all artworks, supports mood/artist/era filter<br>params|
|GET|**/artwork/<id>**|Artwork detail — full data + auto-paired poem by mood tag|
|GET|**/poetry**|Written Wall — all poems, supports mood/poet/genre filter<br>params|
|GET|**/poem/<id>**|Poem detail — full text + auto-paired artwork by mood tag|
|GET|**/artist/<id>**|Artist/poet profile + grid of all their works|
|GET|**/wander**|Wander mode entry page|
|GET|**/wander/next**|AJAX — returns next random Wander piece as JSON (type<br>+ id + data)|
|POST|**/view**|Log a view — body: content_type, content_id, source|
|POST|**/like**|Toggle like — returns {liked: bool, count: int}|
|POST|**/wander/log**|Log Wander action — body: content_type, content_id,<br>action, seconds_spent|



**8.2 Admin Routes (JWT Protected)**

|Method|Route|Description|
|---|---|---|
|GET|**/admin**|Admin dashboard — top liked, most viewed, Wander<br>dwell stats|
|POST|**/admin/artwork/add**|Upload artwork image + metadata, auto-generate<br>thumbnail|
|POST|**/admin/poem/add**|Add poem with full text, teaser, meaning, mood tags|
|POST|**/admin/artist/add**|Add new artist or poet profile with photo upload|
|DELETE|**/admin/artwork/<id>**|Remove artwork and its image file from server|
|GET|**/admin/analytics**|Full engagement analytics — views by source, top liked,<br>Wander seconds_spent|


## **9. User Experience Flows**


**9.1 Gallery Discovery Flow**

  - User lands on homepage and clicks Enter Gallery.

  - Canvas Wall loads with all paintings as framed cards.

  - User filters by mood tag Hope — grid re-renders with matching pieces.


Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document


  - User clicks Girl with Balloon — detail modal opens, view is logged with source: gallery.

  - User reads meaning, sees paired poem (The Guest House by Rumi) in the sidebar.

  - User clicks the like button — count updates instantly via AJAX, like is recorded with
session ID.

  - User clicks the paired poem link — navigates to poem detail view.


**9.2 Wander Flow**

  - User clicks Wander from the navbar.

  - Dark full-screen room loads. One piece appears — no title, no label.

  - 3-second pause. Title, artist name, and brief meaning fade in.

  - User clicks Stay Here — full detail view opens, view logged as source: wander.

  - Seconds spent on this piece logged in wander_log before the user left.

  - User returns and clicks Keep Walking — next random piece appears.


**9.3 Cross-Section Discovery Flow**

  - User is reading poem Still I Rise and clicks the paired artwork thumbnail.

  - System served Guernica — matched on shared mood tag rage.

  - User had never searched for Picasso or war art. The mood system created the discovery.


_This cross-section discovery is the core differentiator. No other digital gallery or poetry platform_
_creates this kind of mood-linked bridge between visual art and literature._

## **10. MVP Scope & Phases**


**Phase 1 — Database & Core Backend**

  - MySQL schema: all 6 tables with constraints and indexes.

  - Seed data: 10 artworks, 8 poems, all artists with bio and tags.

  - Flask routes: gallery, poetry, artwork detail, poem detail, Wander, artist profile.

  - View tracking: POST /view inserts to content_views, increments cached total_views.

  - Like system: POST /like with UNIQUE constraint enforcement, toggle behavior, AJAX
response.

  - Wander /next endpoint: UNION ALL query returning random piece as JSON.


**Phase 2 — Frontend**

  - Homepage with hero banner, dual CTA, section toggle tabs.

  - Canvas Wall: masonry card grid with mood badges, like button, view count, hover effect.


Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document


  - Artwork detail modal: full image, meaning, paired poem teaser, like count.

  - Written Wall: poem card grid with teaser and genre tag.

  - Poem detail view: full poem typography, meaning, paired artwork thumbnail.

  - Wander mode: dark room, 3-second timed title reveal, navigation dots, Keep Walking /
Stay Here.


**Phase 3 — Admin, Analytics & Polish**

  - JWT-protected admin panel for adding/removing artworks, poems, and artists.

  - Image upload with Pillow thumbnail generation.

  - Analytics dashboard: top liked, most viewed, highest Wander dwell time, source
breakdown.

  - Responsive mobile design.

  - About page.

## **11. Future Enhancements**


  - Mood-based editorial collections — curated pages like Rage That Became Beauty or
Wonder at Being Alive, grouping artworks and poems by emotional theme across both
sections.

  - Featured Pairing — a hero-format page presenting one artwork and one poem together as
a weekly editorial piece with extended meaning notes.

  - Wall View toggle — switch between dense gallery wall (many small frames) and focused
single-piece view.

  - Social sharing — share any piece with its meaning pre-populated in the link preview meta
description.

  - User accounts — save liked pieces to a personal collection across sessions, beyond
cookie-based tracking.

  - Multi-language meanings — the meaning field translated for international audiences.

  - Artist solo exhibition view — all works by one artist presented as a virtual solo show with
introductory curatorial text.

## **12. Success Metrics**

|Metric|Target (MVP)|Data Source|
|---|---|---|
|**Average seconds spent per Wander**<br>**piece**|15+ seconds|wander_log.seconds_spent|
|**Like rate (likes / views) on top pieces**|8%+|content_likes / content_views|



Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document







|Cross-section clicks (art to poem or<br>poem to art)|25%+ of detail<br>views|Referrer tracking in content_views|
|---|---|---|
|**Wander stayed vs walked_past ratio**|30%+ stayed|wander_log.action|
|**Content at launch**|10 art, 8 poems|artworks + poems tables|
|**Pages load time (gallery wall)**|< 2 seconds|Browser DevTools / Lighthouse|

## **13. Appendix — Mood Tag Reference**

The following 15 mood tags form the shared vocabulary connecting artworks and poems. All
content must carry at least one tag. Tags drive the automatic pairing system, Wander random
selection, and the mood filter bar.






|Tag|Applies to Art When...|Applies to Poetry When...|
|---|---|---|
|**hope**|Images of aspiration, children, reaching,<br>light breaking through|Poems about dreams, future, possibility,<br>optimism|
|**grief**|Loss, mourning, emptiness, aftermath of<br>war or tragedy|Elegies, loss of loved ones, longing,<br>absence|
|**rage**|Protest art, distorted figures, violent or<br>confrontational imagery|Political poems, anger at injustice, calls<br>to resistance|
|**wonder**|Starry skies, vast nature, the sublime,<br>awe-inducing scale|Poems about the beauty of existence, the<br>universe, small miracles|
|**love**|Portraits, tenderness, intimacy, romantic<br>or maternal subjects|Love poems, devotion, deep human<br>connection|
|**protest**|Political street art, anti-war imagery,<br>social critique|Activist poetry, manifestos, calls to<br>collective action|
|**identity**|Self-portraits, cultural symbols, duality,<br>dual belonging|Poems about selfhood, race, gender,<br>belonging, naming|
|**resilience**|Survival imagery, defiant figures,<br>standing after destruction|Poems about rising, persisting, refusing<br>to be diminished|
|**melancholy**|Muted tones, solitary figures, twilight,<br>bittersweet scenes|Bittersweet poems, nostalgia, quiet<br>sadness, longing|
|**peace**|Tranquil landscapes, symbolic doves,<br>stillness, resolution|Meditative poems, spiritual calm,<br>acceptance|
|**pain**|Physical suffering shown unflinchingly —<br>wounds, contortion, collapse|Poems about chronic pain, trauma,<br>carrying weight|
|**freedom**|Open horizons, birds, barriers being<br>broken, flight imagery|Poems about liberation, escape,<br>unshackling from constraint|
|**loss**|Absence, empty chairs, fading, things<br>that were and are not|Poems about what is missing,<br>impermanence, goodbye|



Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


**Vermillion Gallery** Product Requirements Document






|war|Combat imagery, ruins, civilian suffering,<br>weapons, devastation|War poetry, soldier voices, the cost of<br>conflict|
|---|---|---|
|**joy**|Celebration, color, movement,<br>community, laughter|Joyful poems, gratitude, abundance,<br>delight in living|




_— End of Document —_


Confidential | v1.0 | May 2025 Vermillion Gallery — Final PRD


