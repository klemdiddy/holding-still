# Unitary Fund Microgrant — short-form answers (distilled)

**Status: prepared 2026-12-23; the application has since been submitted.
This is the prepared draft, kept as written on that date, and may differ
from the submitted text.**
Distilled from the full proposal draft
(`unitary-proposal-draft-2026-12-23.md`) to the length the actual
application vehicle — a short form plus a two-minute video — calls
for. The draft remains the backup detail; these are the answers that
go in the form.

---

**Project title**

Holding Still: an open longitudinal characterisation of a NISQ
device — a repeatable pre-registered protocol and reference dataset,
with ibm_kingston as dataset #1.

**Summary (one paragraph)**

Quantum hardware results are usually published as single runs — one
day, one calibration cycle, one best number — while almost nobody
publishes what a device does *repeatedly*, under predictions written
down in advance. I have already run and fully documented that missing
record on IBM's ibm_kingston: a four-day pre-registered baseline
(CHSH and GHZ-16 repeated across four days and calibration cycles;
the day-to-day spread is statistically indistinguishable from shot
noise alone), same-session readout calibration and error mitigation
(corrected CHSH 2.803 ± 0.012), a completed VQE study of the H₂
ground state whose hardware dissociation curve lands its equilibrium
exactly on the simulator value, and a GHZ-32 prediction test whose
registered prediction missed — and is reported as a miss, in full,
because that is what the protocol is for. The grant funds turning
this private notebook into public infrastructure: the complete open
dataset, the method written up as a repeatable protocol anyone with
a free account can run on any backend, a Metriq submission, and the
one remaining pre-registered experiment.

**What the funds build**

1. **The open dataset** — the counts for every job at the
   granularity the record holds them (full distributions for 60 of
   111 jobs; labelled recorded summaries for the rest), analysis
   code including a script that recomputes every headline statistic
   from the counts, circuit definitions, pre-registration records,
   and the invalid runs flagged with their reasons, in a public
   repository with a DOI-minted archive copy. (Assembled and
   verified locally; published as Milestone 1, before submission,
   whether or not the grant is awarded.)
2. **The protocol** — a documented, step-by-step longitudinal
   characterisation protocol, including the pre-registration
   template, written for users with a free IBM account and no
   institutional support.
3. **A Metriq submission** of the baseline and each subsequent
   result.
4. **The remaining forward work under the protocol** — the
   readout-corrected GHZ ladder (prediction already frozen and
   hashed in the repository), extension of the baseline series to
   more days, and, if feasible, a replication week on a second
   backend.
5. **A free public write-up** of the whole project.

**Budget ($4,000 total)**

| Line | Amount |
|---|---|
| Applicant researcher time (~41 hours) | $1,410 |
| Cloud compute beyond the free allowance (forward program only — the VQE phases and GHZ-32 test are complete and ran inside the free allowance at $0 of grant money) | $1,050 |
| Hosting, domain, and archiving | $150 |
| Open-publication and dissemination | $150 |
| Contributions to open-source tools used by the project | $250 |
| Equipment upgrades & software licenses (forward upgrades to the laptop the project already runs on; nothing reimburses a past purchase) | $450 |
| Internet connectivity ($90/month × 6 months, the applicant's actual billed rate) | $540 |
| **Total** | **$4,000** |

**Links**

- Dataset repository: ⟦REPOSITORY URL — fill in at publication;
  Milestone 1 publishes it before submission⟧
- Metriq: ⟦submission link — created at Milestone 1⟧

**Applicant background**

An independent researcher with no institutional affiliation, working
in his own time on a free IBM Quantum account. In December 2026 he
ran a 111-job experiment series with pre-registered predictions at
its core on ibm_kingston —
baseline repeats, error mitigation, a complete VQE hardware study,
and a prediction test that missed and was published anyway — with
full cost accounting and every statistic recomputable from the raw
counts. No agency or vendor program funds an unaffiliated individual
to characterise one named quantum computer and give the data away;
the preliminary work was done for exactly $0 of funding.

---

**The video.** The application also includes a two-minute video. The
script is prepared (`unitary-video-script-2026-12-23.md`, 319
words, re-cut 2026-12-23 to the four-day record — completed VQE and
the GHZ-32 miss included — with numbers and caveats intact). It is to be **recorded walking
the published repository** — the dataset, the pre-registration log,
and the frozen, hashed prediction on screen — so the video and the
repo corroborate each other. Recording and submission remain the
applicant's decision; nothing has been recorded or submitted.
