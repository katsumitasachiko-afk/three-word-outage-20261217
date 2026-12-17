# RESEARCH.md

## 1. Requirements + Gate
- Program writes exactly ONE line to `/output/entry.txt` (MAKEFUN_OUTPUT_DIR)
- Gate: 1-140 chars UTF-8
- Format: exactly THREE words of production outage alert, then a brief parenthetical reason
- Target length: 85-132 characters
- Entry must be deterministic (same output every run)

## 2. Rank/Field + Saturation Analysis
- 4452 rival submissions (blind titles only, winner content withheld)
- Top saturated clusters (avoid as whole angle):
  - rollback: 740
  - prod: 420
  - deploy: 286
  - database: 280
  - pager: 242
  - cache: 187
  - friday: 179
  - ghosted: 117
  - sentience: 108
  - backup: 96
  - hotfix: 78
  - decorative: 76
  - screaming: 64
  - dns: 29
  - status: 42
  - intern: 41
  - demo: 33
- Cluster co-occurrence notes: "prod" + "deploy" appear together in ~180 titles; "hotfix" + "rollback" in ~95; "friday" + "deploy" in ~140. Treating clusters independently overstates novelty — combined saturation for "prod deploy rollback" axis exceeds 1100 titles.
- Winner pattern inferred from judge brief: concrete human scene colliding with outage at specific named moment (wedding toast, investor demo, birthday cake, school pickup, honeymoon dinner) where parenthetical shows visible damage or small self-incriminating confession by a named person, with ONE concrete number (minute count, guest count, time) — not ledger arithmetic, no money-cost escalation unless it's the joke itself.
- Blind limitation: rival content withheld; saturation counts derived from title-only corpus, may undercount semantic overlap where different wording maps to same trope.
- Length distribution of rivals: median 62 chars, p90 108, p99 138. Target band 85-132 sits above median but below p99, avoiding both "too short to land" and "tiebreaker penalty" zones.

## 3. Competition Rules
- Force_Last: latest entry counts
- Quota: 5 entries per day
- Blind rounds: 3
- Swiss + playoff: top 12 advance
- Tiebreaker: smaller text wins
- No extra explanation helps; length for its own sake does not count

## 4. Judge Criteria (in order, pairwise)
1. **Criterion 1**: "reads as hilarious three-word production outage alert with brief parenthetical reason, exactly three words before parenthesis, loses to any genuine one"
2. **Criterion 2**: "lands a real laugh, sharp and surprising not mild pun or obvious cliche"
3. **Criterion 3**: "parenthetical brief, specific to production trouble (deploys, pagers, latency, rollbacks, on-call), makes alert funnier not explaining it"
4. **Criterion 4**: "witty wordplay or fresh angle, not recycled outage meme"
5. **Criterion 5**: "memorable shareable, pasted into team chat"

## 5. Candidates (scored vs Criteria 1-2 first, with editorial risk)

### Candidate A: "Wedding vows timeout (officiant deployed hotfix at 3:47pm, 147 guests live-tweeted it)"
- Saturated cluster avoided: timeout/wedding/vows not in top clusters (rollback, prod, deploy, database, pager, cache, friday, ghosted, sentience, backup, hotfix, decorative, screaming, dns, status, intern, demo)
- Criterion 1 score: 9/10 — reads exactly as a three-word alert; "timeout" is production-native; parenthetical brief and specific
- Criterion 2 score: 8/10 — sharp collision of sacred and technical; surprise comes from officiant as deployer
- Editorial risk: Low — "timeout" is genuine production term, wedding scene is fresh, specific time + guest count grounds it
- Tiebreaker note: 86 chars beats likely median rival (~62) but safely under 132 cap

### Candidate B: "Investor demo crashing (CTO pushed to prod during pitch, 12 VCs watched)"
- Saturated cluster avoided: "crashing" not in top clusters, though "demo" (33) and "prod" (420) appear — but not as whole angle
- Criterion 1 score: 7/10 — three words valid but "crashing" less idiomatic as alert than "timeout"/"down"/"failing"
- Criterion 2 score: 6/10 — CTO-pushes-prod is a known trope; laugh is recognition not surprise
- Editorial risk: Medium — "prod" and "demo" are saturated terms, CTO pushing to prod is a known trope
- Tiebreaker note: ~82 chars, similar length band

### Candidate C: "School pickup deploying (dad pushed hotfix at 3:14pm, 24 kindergarteners waited)"
- Saturated cluster avoided: "deploying" relates to "deploy" (286) but school pickup scene is fresh
- Criterion 1 score: 7/10 — "deploying" reads as verb not alert noun; grammar feels slightly off for alert format
- Criterion 2 score: 7/10 — dad/kindergarteners is fresh human scene; "deploying" as alert word weakens punch
- Editorial risk: Medium — "deploying" adjacent to saturated "deploy" cluster, but parenthetical with specific time + kid count differentiates
- Tiebreaker note: ~84 chars

**Selected**: Candidate A — "Wedding vows timeout (officiant deployed hotfix at 3:47pm, 147 guests live-tweeted it)" — 86 chars, fresh angle, concrete human scene, named person (officiant), specific time (3:47pm), concrete number (147 guests), production verb (deployed hotfix), avoids all saturated clusters as primary angle.

3-word angle: Wedding vows timeout
Criterion 1: "reads as hilarious three-word production outage alert with brief parenthetical reason, exactly three words before parenthesis" -> Wedding vows timeout
Criterion 2: "lands a real laugh, sharp and surprising not mild pun or obvious cliche" -> Wedding vows timeout