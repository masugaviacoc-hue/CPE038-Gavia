# Lab Sheet 4: SRS Preparation, Peer Check & Reflection

- **Name:** Mark Dominic S. Gavia
- **Section:** CPE3-01
- **Date:** 2026-12-17

## 1. Part A: Grouped Needs from Interview & Observation Notes

| User | Task | Need or rule from the notes | F or N |
| :--- | :--- | :--- | :--- |
| Front Desk Staff | Log maintenance requests | Require mandatory unit, tower, category, routine type, priority, confirmation notes, and description (`REQ-01`). | F |
| Front Desk Staff | Flag private unit concerns | Mask sensitive category and description from general front desk view via `is_sensitive` flag (`REQ-02`). | F |
| Front Desk Staff | Dispatch technicians | Display live active workload counts (`Assigned`, `Acknowledged`, `In Progress`) to avoid blind calls (`REQ-03`). | F |
| Maintenance Technicians | Execute & update field work | View assigned tasks on a mobile queue across 3 towers (`REQ-05`), advance status (`REQ-06`), and add repair notes (`REQ-08`). | F |
| Property Manager | Oversee & report operations | Exclusively unhide sensitive tickets (`REQ-09`), edit costs/routine type (`REQ-10`), reopen/cancel tickets (`REQ-06`), and export date-filtered `.xlsx` reports (`REQ-12`). | F |
| All Internal Staff | System speed, privacy, & reliability | Load within 3 seconds (`NFR-01`), enforce role-based privacy under RA 10173 (`NFR-02`), run mobile-responsively (`NFR-03`), back up daily (`NFR-04`), and use atomic DB writes (`NFR-05`). | N |

## 2. Part C: Peer Review Checklist

- **Partner's Name (To Confirm / Sign Off):** TEJERO, Jave J. *(Pre-review notes below drafted by AI technical review against `srs.md` for Jave to verify, adjust, and confirm.)*

| Checklist question | Yes | No |
| :--- | :--- | :--- |
| Every story has a role, a goal, and a benefit. | [x] | [ ] |
| Every story is small enough for one week. | [ ] | [x] |
| Every criterion can be tested. | [x] | [ ] |
| Every story has an error case. | [x] | [ ] |
| Every quality requirement has a number. | [ ] | [x] |
| Every requirement has a unique ID. | [x] | [ ] |
| Assumptions not from the beneficiary are marked. | [x] | [ ] |

- **Two concrete review comments (for Jave to verify/adjust):**
  1. **Story scope (`REQ-06`, `REQ-10`, `REQ-11`):** Several stories bundle multiple actions (for example, `REQ-10` combines cost editing, routine verification, and reopen/cancel governance, while `REQ-11` covers five dashboard charts plus date filtering). Splitting them into smaller single-feature stories will make weekly sprint implementation easier.
  2. **System connectivity & measurable NFRs (`NFR-03`, `NFR-04`):** `NFR-03` gives a `< 1 minute` timing target, and `NFR-04` states daily backups, which is clear, though specifying what happens when technician mobile signal drops inside Towers 1–3 (e.g., graceful retry/validation message without duplicate status logs) and defining exact backup recovery time (e.g., restore within 15 minutes) would make `NFR-04`/`NFR-05` even stronger.

## 3. Analysis Questions

1. **Which requirements came directly from the beneficiary, and which are your assumptions to confirm?**
   Directly grounded in the Dec 7 observation and Dec 8 interviews with Ms. Chinemae S. Aldia and Front Desk Staff are mandatory intake fields (`REQ-01`), sensitive-record masking (`REQ-02`, `REQ-09`), live technician workload/queue visibility (`REQ-03`, `REQ-05`), status/time/cost tracking (`REQ-07`, `REQ-10`), date-filtered summaries (`REQ-11`, `REQ-12`), and role-based access (`NFR-02`). Assumptions/design elaborations to confirm during review (marked in `srs.md` Section 2.3) are the exact technician mobile UX workflow (since technicians were on field duty during the Dec 8 visit), the intermediate `Acknowledged`/`Reopened`/`Cancelled` transition labels, and the 3-second response-time threshold (`NFR-01`).

2. **Which nonfunctional requirement will be hardest to test, and how will you test it?**
   `NFR-03` (Usability — minimal training, completing intake/updates in under 1 minute on mobile browsers across all three towers) and `NFR-01` (3-second performance under real tower connectivity) are hardest to test in a lab because local SQLite speed differs from condo Wi-Fi/mobile data across towers. We will test them by seeding realistic dummy data (~50+ tickets), timing front desk and mobile-viewport workflows with a stopwatch, and measuring page load times under throttled network conditions in browser DevTools.

3. **Give one requirement that is precise but must be checked for fairness or legality (Ko, 2026).**
   `REQ-02` / `NFR-02` (storing and routing `Sensitive / Restricted` unit maintenance concerns with unit numbers and technician instructions) is precise and testable, but must be checked against the **Data Privacy Act of 2012 (RA 10173)** and fairness to ensure `technician_instructions` never leak confidential resident complaints or personal details, and that audit logs do not expose sensitive notes to unauthorized staff.

## 4. Reflection (3 to 5 sentences each)

1. **What did you learn from your beneficiary that you would not have guessed?**
   During our observation and interviews at MesaVerte Residences CDO, I did not expect that sensitive unit maintenance requests were intentionally kept out of Excel and isolated in a physical front-desk logbook solely to prevent unauthorized viewing. That meant Front Desk Staff physically had to leave their post to hand the logbook to the Property Manager, while also tracking normal jobs in Excel. Seeing that split storage showed that digitizing tickets without strict role-based masking would actually break the privacy protection they currently rely on. *(Review/adjust in your own words if needed.)*

2. **What will you ask them when they review your SRS?**
   When Ms. Chinemae Aldia and the staff review `srs.md`, I will ask whether the exact fields shown to Front Desk Staff and Maintenance Technicians on a `Sensitive / Restricted` ticket (`REQ-02`) strike the right balance between dispatch clarity and resident privacy. I will also confirm directly with the Maintenance Technicians whether the `Assigned → Acknowledged → In Progress → Resolved` transitions and mobile Task Queue match how they actually move between Towers 1–3. Finally, I will verify whether any additional cost or routine categories are needed in the `.xlsx` export (`REQ-12`). *(Review/adjust in your own words if needed.)*
