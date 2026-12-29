# Keyterm Health Report — v1r4t

Speaker: **Dhruva Vura** · builds agentic AI, speech/eval systems, and full-stack products.
This profile is scored like the speech evaluations I build — plain version first: who I am, what I've shipped, and how to reach me.

## Speaker dossier

| Field | Detail |
|---|---|
| Name | Dhruva Vura (`v1r4t`) |
| Base | Bengaluru, Karnataka, India |
| Education | B.Tech Computer Science, Amrita Vishwa Vidyapeetham |
| Role | Vice President, National Student Data Corps — Amrita Bengaluru (NSDC AVV-B) |
| Focus | Agentic AI · evaluation harnesses · speech & language tech · full-stack products |
| Status | Looking for opportunities — internships and early-career AI roles |
| Activity | 471 contributions in the last year · 21 owned repos (checked Dec 2026) |

## Glossary — stack, mapped to proof

- **Languages:** Python (LexiForge, JARVIS backend) · TypeScript (VOYAQ, nsdcaseb, Portfolio) · JavaScript · Java · PLpgSQL (Supabase schema)
- **Frontend:** React 19 · Next.js 16 · Vite · Tailwind CSS · GSAP + Lenis · WebGL2/canvas
- **Backend & data:** FastAPI · Supabase (Postgres, Auth, Realtime, Storage, RLS) · Cloudflare Workers + D1 · Upstash Redis
- **AI & speech:** Gemini · agentic decision loops · ASR keyterm evaluation · Deepgram / Sarvam / Laya voice layers
- **Testing:** Vitest · Playwright · pytest

## Endpoint A — critical terms selected (pinned work)

Glossary: 21 repos. Slots available: 200. Critical terms selected: the 4 pinned below.

### 001 · [VOYAQ](https://github.com/v1r4t/VOYAQ) — group trip planning without the group-chat chaos

A collaborative trip planner for Indian students: squads vote on destinations, share budgets as anonymous ranges (the median becomes the per-person target), and lock dates — then AI generates the itinerary.

- **How it works:** invite-code squad rooms, destination voting/locking, date coordination, custom polls, a 9-tab destination hub, and an offline-ready PWA toolkit (packing lists, budget calculator, 15 currencies + INR)
- **Stack:** Next.js · React 19 · TypeScript · Tailwind · Supabase (Postgres/Auth/Realtime) · Gemini · Upstash Redis · service worker
- **Proof:** 175 tests passing · 26 states covered · [live](https://voyaq.vercel.app)

### 002 · [JARVIS](https://github.com/v1r4t/JARVIS) — AI-assisted recruitment platform

Full-stack platform for screening candidates: resume upload and AI summarisation, role-aware interview flow with browser recording, transcript autosave, and strict three-part scoring (resume / interview / behaviour) with retry handling.

- **How it works:** Supabase auth with candidate/admin routing; FastAPI verifies tokens and persists uploads; admin review with search, stage updates, bulk actions, and an audit log
- **Stack:** React + Vite · FastAPI · Supabase (schema + RLS, Storage) · pytest coverage
- **Proof:** working candidate and admin flows end-to-end · [repo](https://github.com/v1r4t/JARVIS) · [live](https://jarvis-eight-black.vercel.app)

### 003 · [nsdcaseb](https://github.com/v1r4t/nsdcaseb) — NSDC Amrita Bengaluru, as a desktop in the browser

The live chapter site for the National Student Data Corps at Amrita Bengaluru, modelled as a retro desktop: Events, Projects, Team, Achievements, Archive, and Recruit open as windows/apps.

- **How it works:** per-event registration windows with capacity tracking; content served from same-origin APIs and maintained via an admin console — no redeploy to publish a new event
- **Stack:** TypeScript SPA (Vite) · Cloudflare Worker + D1
- **Proof:** live chapter home at [nsdcaseb.xyz](https://nsdcaseb.xyz) · BUG TO BREACH drew 190 students · I serve as chapter Vice President

### 004 · [LexiForge](https://github.com/v1r4t/LexiForge) — keyterm-risk harness for Gnani Prisma v3.0

Hinglish banking calls allow 200 keyterms per request, but enterprise glossaries hold thousands. LexiForge measures whether a candidate keyterm list actually helps: it runs controlled arms on the **same audio**, then scores term recall, insertions, WER, and paired deltas into a Keyterm Health Report with an A/B verdict.

- **Endpoints:** A — critical terms (brand/product/must-have) must improve; B — all real terms must stay within the harm margin
- **Stack:** Python (primary) · ASR evaluation · paired control arms (baseline / selected / mismatched / hard-negative / oracle)
- **Scope, honestly:** Hinglish banking speech only; current evidence is a synthetic TTS pilot, not customer recordings

### In the glossary, not selected — Jadal

Agentic, physics-informed canal water allocation for warabandi irrigation: current water, crop, and canal constraints go in; a fairer allocation plan comes out, explained through a multilingual voice layer (Deepgram, Sarvam, Laya). Built overnight with a 4-person team — **3rd place, NIMBUS 2026**. [Case study](https://www.linkedin.com/posts/dhruva-vura_hackathon-jadal-ai-activity-7513102678994976768-IHHA)

## Arms — why this page looks like an eval report

| Arm | What it is | Result |
|---|---|---|
| `baseline` | No profile README | Visitor learns nothing |
| `selected-200` | This page — dossier, selected work, proof, contact | **PASS** |
| `mismatched-200` | Generic "passionate developer" template, 200 buzzwords | Off-domain terms inserted; no evidence |
| `hard-negative-200` | Stats widgets only — looks technical | Close to real proof, actually empty |
| `oracle-200` | [Portfolio](https://dhruva-portfolio.dhruvav0308.workers.dev) — every expected term present | Upper bound; too long to skim |
| `static-head-200` | Same 3-line bio pasted everywhere | Stale in every context |

## Endpoint B — all real terms

Skim-ability: dossier and project links are above the fold; the joke is below the evidence. No widgets were harmed.

## Verdict

**SHIP `selected-200`** — A (critical terms: projects, proof, contact) improves; B (skim-ability) holds.
Evidence above is live links and repo READMEs, not claims.

[Portfolio](https://dhruva-portfolio.dhruvav0308.workers.dev) · [LinkedIn](https://www.linkedin.com/in/dhruva-vura/) · [Instagram](https://www.instagram.com/dhruvvv.duh) · dhruvav0308@gmail.com
