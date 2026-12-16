# Software Requirements Specification (SRS)

- **System:** MesaVerte Residences CDO Integrated Maintenance Management System
- **Student:** Mark Dominic S. Gavia
- **Section:** CPE3-01
- **Course:** CPE 038 – Software Design
- **Milestone:** Milestone 2 (Based on ISO/IEC/IEEE 29148:2018 simplified course structure)
- **Date:** 2026-12-17

---

## 1. Introduction

- **1.1 Purpose:** Specify the functional and nonfunctional requirements for the **MesaVerte Residences CDO Integrated Maintenance Management System**, a purely software, browser-based web application that unifies maintenance request intake, technician dispatch and live status tracking, role-based privacy governance, and management reporting across three connected sub-systems.
- **1.2 Scope:**
  - **Included:** Standardized ticket intake and technician workload-based dispatch (Sub-System 1), mobile-friendly technician task queue with automatic lifecycle timestamps and field notes (Sub-System 2), and Property Manager oversight, sensitive-record unmasking, cost/routine editing, ticket reopen/cancel authorization, analytics, and `.xlsx` export (Sub-System 3) for internal staff across all three residential towers.
  - **Out of Scope (Limitations):** Direct resident login (Front Desk Staff encode walk-in, call, and Messenger requests), custom hardware or IoT sensors, billing/payment collection, accounting/payroll processing, and spare-parts purchasing/inventory.
- **1.3 Beneficiary:** MesaVerte Residences CDO (26 Osmeña Ext. Street, Cagayan de Oro City, Misamis Oriental); Contact Person: **Ms. Chinemae S. Aldia, Property Manager**.
- **1.4 Definitions & Acronyms:**
  - **SRS:** Software Requirements Specification
  - **FDS:** Front Desk Staff
  - **PM:** Property Manager
  - **REQ-XX:** Functional requirement identifier (mapped to `FR-1.1`–`FR-3.4`)
  - **NFR-XX:** Nonfunctional (quality) requirement identifier

---

## 2. Overall Description

- **2.1 Users & Roles:**
  - **Admin / Front Desk Staff (4–6 personnel):** Receive resident requests (walk-in, phone, Messenger), encode validated tickets, assign available technicians using live workload counts, search/filter shift queues, and reassign reopened tickets.
  - **Maintenance Technicians (4–6 personnel):** View assigned tickets on mobile browsers across the three towers, acknowledge/start/resolve tasks, and submit field repair notes.
  - **Property Manager / Site Supervisor (1–2 personnel):** Unmask and oversee sensitive/restricted tickets, record/edit maintenance costs and routine classifications, authorize ticket reopening or cancellation, and view/export date-filtered reports.
- **2.2 Operating Environment:** Existing office desktop browsers at the Lobby Front Desk and Property Management Office, plus mobile web browsers on technician smartphones across Towers 1–3; planned Django 5.2 LTS (Python 3.12) MVT backend with SQLite (development) / MySQL (production), Chart.js, and `openpyxl`.
- **2.3 Assumptions (to confirm with beneficiary during SRS review):**
  - *Assumption 1 (Technician workflow):* During the Dec 8 interviews, Maintenance Technicians were deployed on field duties, so their paper-slip and callback workflow was documented through explanations from the Property Manager and Front Desk Staff. Direct confirmation from technicians is needed on the mobile queue UX and field note workflow.
  - *Assumption 2 (Design elaborations):* The intermediate status `Acknowledged`, Manager-exclusive `Reopened` and `Cancelled` transitions, and the exact 3-second response-time target are technical design elaborations added to satisfy PM oversight and visibility goals and must be confirmed with Ms. Aldia.
  - *Assumption 3 (Device connectivity):* Technicians have reliable smartphone browser access (Wi-Fi or mobile data) inside all three residential towers.
- **2.4 Realistic Constraints (CMO No. 87, s. 2017):**
  - **Economic:** Purely software solution using existing desktop computers and staff smartphones with zero custom hardware/IoT cost and low-cost web deployment (SQLite/MySQL).
  - **Ethical / Legal:** Confidential resident unit maintenance concerns and staff/resident references must comply with the Data Privacy Act of 2012 (Republic Act No. 10173), requiring role-based masking of sensitive fields and exclusion of internal logbooks from public outputs.
  - **Social / Usability:** Front Desk Staff (~50 daily front-desk entries across shifts) and field technicians need intuitive browser screens requiring minimal training and eliminating manual logbook handoffs.
  - **Operational / Technical:** Operations span three residential towers with multiple shifts, requiring live cross-shift visibility and atomic status/timestamp updates rather than a stationary lobby logbook.
- **2.5 Design & System Connectivity Overview:**
  - **Three-Tier Web Architecture:** Desktop browsers (Front Desk & Property Manager) and mobile browsers (Maintenance Technicians across Towers 1–3) connect over HTTP/HTTPS through Django URL routing and role-based auth middleware to a shared SQLite (development) / MySQL (production) database (`auth_user`, `user_profile`, `ticket`, `ticket_audit_log`).
  - **Inter-Sub-System Data Flow:** **Sub-System 1** writes intake tickets, `is_sensitive` flags, and assigned technician IDs; **Sub-System 2** reads assigned queues and writes live lifecycle status transitions, field notes, and `ticket_audit_log` timestamps back to the shared database; **Sub-System 3** enforces `is_sensitive` masking rules, cost/routine edits, and `Reopened`/`Cancelled` transitions while feeding Chart.js analytics and `openpyxl` `.xlsx` exports.
  - **Key Connectivity Risk:** Technician smartphones moving inside elevators/corridors across Towers 1–3 may experience intermittent Wi-Fi or mobile signal, so form submissions and status transitions must handle retries cleanly without duplicate audit logs (`NFR-05`).

---

## 3. Functional Requirements (User Stories)

### Sub-System 1: Maintenance Request Intake & Dispatch

#### `REQ-01` (`FR-1.1`): Standardized Ticket Creation
- **Source:** Observation (Dec 7); FDS Q2
- **User Story:** As a Front Desk Staff member, I want to create maintenance tickets with mandatory fields (unit number, tower, category, routine type, priority, contact confirmation notes, and detailed description), so that incomplete requests no longer force repeated callbacks or resident visits.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given all mandatory fields are filled, When I submit the ticket form, Then the system saves the ticket with status `Submitted` (or `Assigned` if a technician is selected), logs `created_at`, and displays the generated `ticket_code`.
  - **AC2 (Error):** Given any mandatory field (e.g., tower, unit number, or description) is blank, When I submit the form, Then the system blocks saving, highlights the missing fields, and preserves my entered inputs.

#### `REQ-02` (`FR-1.2`): Sensitive / Restricted Ticket Masking
- **Source:** Observation (Dec 7); FDS Q1; PM Q10
- **User Story:** As a Front Desk Staff member, I want to flag a confidential unit concern with a "Sensitive / Restricted" checkbox during intake, so that sensitive descriptions are hidden from general front desk views and restricted to the Property Manager.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given I check `is_sensitive` and submit a ticket, When Front Desk Staff view the dashboard, Then only essential dispatch info (`ticket_code`, tower/unit reference, priority, status, assigned technician) is shown while the sensitive category and confidential description appear masked (`[Restricted - Sensitive]`).
  - **AC2 (Success — Technician scope):** Given a sensitive ticket is assigned to a technician, When that technician opens their queue, Then they see only `technician_instructions` and unit location, never the confidential resident description.
  - **AC3 (Error):** Given a Front Desk or Technician account attempts to access the unmasked sensitive ticket detail URL directly, When the server checks permissions, Then it denies access (HTTP 403) and keeps sensitive fields hidden.

#### `REQ-03` (`FR-1.3`): Live Technician Workload Visibility & Dispatch
- **Source:** Observation (Dec 7); FDS Q3; FDS/PM Q5–Q6
- **User Story:** As a Front Desk Staff member, I want to view each technician's active workload count (`Assigned`, `Acknowledged`, `In Progress`) before assigning a ticket, so that I can dispatch available staff without blind phone calls.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given technicians hold active and completed tickets, When I open the dispatch selector, Then each technician's active count includes only `Assigned`, `Acknowledged`, and `In Progress` tickets (excluding `Resolved` and `Cancelled`).
  - **AC2 (Error):** Given I try to assign a ticket to an invalid or inactive user account, When I submit the assignment, Then the system rejects the assignment and displays `"Selected technician is unavailable or invalid."`

#### `REQ-04` (`FR-1.4`): Cross-Shift Search and Filter Controls
- **Source:** Observation (Dec 7); FDS Q1, Q4
- **User Story:** As a Front Desk Staff member, I want to search and filter maintenance tickets by status, tower, date, priority, and category, so that shift handovers and resident status inquiries take seconds instead of checking both a logbook and Excel.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given multiple tickets exist across towers and shifts, When I filter by `Tower A` and status `In Progress`, Then only matching tickets are displayed.
  - **AC2 (Error):** Given search/filter criteria match zero tickets, When I apply the filter, Then the system displays `"No matching tickets found"` without throwing an error.

---

### Sub-System 2: Technician Workflow, Status & Audit Tracking

#### `REQ-05` (`FR-2.1`): Mobile-Friendly Technician Task Queue
- **Source:** FDS/PM Q5, Q7
- **User Story:** As a Maintenance Technician, I want a mobile-friendly digital task queue showing my assigned tickets and repair instructions, so that I no longer rely on paper work slips or return to the lobby logbook between towers.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given tickets are assigned to me, When I log in on a smartphone browser, Then I see my assigned ticket cards with unit/tower location, priority, and `technician_instructions`.
  - **AC2 (Error):** Given I have no currently assigned tickets, When I open my queue, Then the system displays `"No active tasks assigned"` cleanly.

#### `REQ-06` (`FR-2.2`): Role-Enforced Ticket Status Lifecycle
- **Source:** Observation (Dec 7); FDS/PM Q7; PM Q10
- **User Story:** As a Maintenance Technician, I want to update my assigned ticket through `Assigned → Acknowledged → In Progress → Resolved`, while reserving `Reopened` and `Cancelled` transitions for the Property Manager, so that everyone sees live progress and governance rules are enforced.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given a ticket assigned to me is in `Assigned`, When I click `Acknowledge`, `Start Work`, and `Mark Resolved` in order, Then the status advances sequentially to `Acknowledged`, `In Progress`, and `Resolved`.
  - **AC2 (Error):** Given a Technician or Front Desk user attempts to trigger `Reopened` or `Cancelled`, When the server validates role permissions, Then it blocks the transition with `"Only the Property Manager can reopen or cancel tickets."`
  - **AC3 (Success — Reopened flow):** Given the Property Manager reopens a `Resolved` ticket, When its status changes to `Reopened`, Then it returns to Front Desk Staff for reassignment.

#### `REQ-07` (`FR-2.3`): Automatic Status Timestamps, Audit Log & Time Consumed
- **Source:** PM Q8, Q9
- **User Story:** As a Property Manager, I want every ticket status transition to record the timestamp, responsible user, and remarks automatically and calculate `time_consumed_minutes`, so that work durations and history remain accurate even when tickets are reopened.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given a ticket moves from `In Progress` (`started_at`) to `Resolved` (`resolved_at`), When the transition completes, Then `ticket_audit_log` appends `(previous_status, new_status, changed_by, notes, changed_at)` and updates `time_consumed_minutes` without erasing prior log entries.
  - **AC2 (Error):** Given a database error occurs during a status update, When the transaction fails, Then the status and audit log roll back atomically so they never go out of sync.

#### `REQ-08` (`FR-2.4`): Technician Field Feedback Notes
- **Source:** FDS/PM Q6
- **User Story:** As a Maintenance Technician, I want to attach repair feedback and clarification notes directly on a ticket, so that Front Desk Staff and the Property Manager can read updates immediately without callback delays.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given an assigned ticket is open in my queue, When I enter repair notes and save, Then the notes appear live on the ticket audit timeline for authorized staff.
  - **AC2 (Error):** Given I submit an empty note action where a clarification reason is required (or exceed field length limits), When I click Save, Then the system prompts `"Please enter valid field notes"` and does not save an empty log.

---

### Sub-System 3: Management Oversight, Privacy Control & Reporting

#### `REQ-09` (`FR-3.1`): Property Manager Sensitive Record Unhiding
- **Source:** Observation (Dec 7); PM Q10
- **User Story:** As the Property Manager, I want exclusive permission to unhide full confidential details of `Sensitive / Restricted` tickets, so that private unit matters are managed digitally without front desk exposure.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given I am logged in as Property Manager and enable `"Show Sensitive Records"`, When I inspect a flagged ticket, Then the full confidential description and category are visible.
  - **AC2 (Error):** Given my session expires or I log out on a shared office PC, When the page refreshes, Then unmasked sensitive records are hidden and require re-authentication.

#### `REQ-10` (`FR-3.2`): Cost Editing, Routine Verification & Reopen/Cancel Authority
- **Source:** PM Q8, Q9, Q10
- **User Story:** As the Property Manager, I want to input or edit `maintenance_cost`, verify `routine_type` (`Routine`/`Reactive`), review assigned workers and time consumed, and authorize reopening or cancellation, so that financial and operational oversight stays accurate.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given I open a ticket management modal as Property Manager, When I update `maintenance_cost` to `2500.00` and `routine_type` to `Reactive`, Then the ticket updates immediately and reflects in dashboard cost totals.
  - **AC2 (Error):** Given I enter a negative value (`-100`) for `maintenance_cost`, When I save, Then the system displays `"Maintenance cost cannot be negative"` and rejects the update.

#### `REQ-11` (`FR-3.3`): Interactive Date-Filtered Analytics Dashboard
- **Source:** PM Q8, Q9
- **User Story:** As the Property Manager, I want date-filtered summary metrics and charts (tickets by status, routine vs. reactive, workload by worker, average time consumed, and total cost) distinguishing created vs. resolved dates, so that I can monitor performance accurately in real time.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given I select a date range (`Dec 1 – Dec 15`), When the dashboard loads, Then KPI cards and Chart.js visualizations display accurate totals and separate created-in-range from resolved-in-range counts.
  - **AC2 (Error):** Given I set an end date earlier than the start date, When I apply the date filter, Then the system displays `"End date must be on or after start date"` without querying invalid ranges.

#### `REQ-12` (`FR-3.4`): Date-Filtered Excel (`.xlsx`) Report Export
- **Source:** PM Q8, Q9
- **User Story:** As the Property Manager, I want to export clean, date-range-filtered summary and detailed ticket reports to `.xlsx`, so that management summaries require no manual logbook-to-Excel consolidation.
- **Acceptance Criteria:**
  - **AC1 (Success):** Given a valid date filter is applied, When I click `Export Excel (.xlsx)`, Then the system downloads a formatted `.xlsx` workbook containing summary KPIs and detailed ticket rows (created/resolved dates, routine type, worker, time consumed, cost).
  - **AC2 (Error):** Given zero tickets match the selected date range, When I click export, Then the system informs `"No ticket records found for the selected date range"` (or exports an empty-state header sheet cleanly without crashing).

---

## 4. Nonfunctional Requirements (Measurable)

| ID | Category | Measurable Requirement | Reason / Source |
| :--- | :--- | :--- | :--- |
| `NFR-01` | Performance | Ticket searches, filter updates, and dashboard KPI queries shall load within **3 seconds** under normal office usage (~50+ daily entries across 3 towers). | Slow browser responses would push staff back to phone calls and paper slips (Observation Dec 7; Proposal Section 3.3). |
| `NFR-02` | Security & Access Control | All users shall sign in with individual credentials; role-based access control shall enforce that 100% of `is_sensitive` confidential fields remain masked/blocked for Front Desk and Technician roles and accessible only to the Property Manager. | Required by Ms. Aldia (PM Q10) and Data Privacy Act of 2012 (RA 10173). |
| `NFR-03` | Usability | Browser-based screens shall be mobile-responsive for technician smartphones (360 px+ viewports) and intuitive enough that a trained staff member can log or update a ticket in **under 1 minute** with minimal training. | Technicians work across 3 towers on phones; Front Desk handles ~50 entries/day (Observation Dec 7; Proposal Section 3.3). |
| `NFR-04` | Data Protection & Recovery | The system shall perform **daily automated database backups** and maintain a documented recovery procedure capable of restoring ticket and audit records after accidental loss or DB failure. | Replaces fragile paper logbooks and standalone Excel files without risking record loss (Proposal Section 3.3). |
| `NFR-05` | Reliability & Data Integrity | All ticket status transitions and `ticket_audit_log` writes shall execute inside **atomic database transactions** so status, timestamps, and `time_consumed_minutes` never go out of sync (0 orphaned audit states). | Prevents discrepancies between current status and historical date/time summaries (PM Q8, Q9). |

---

## 5. Traceability Matrix

| Requirement ID | Proposal Ref | Source (Observation / Interview) | Use Case (Week 6) | Design Element (Weeks 7–8) | Test Case (Week 11) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `REQ-01` | `FR-1.1` | Observation (Dec 7); FDS Q2 | — | Sub-System 1 Intake Modal & `ticket` table | — |
| `REQ-02` | `FR-1.2` | Observation (Dec 7); FDS Q1; PM Q10 | — | Sub-System 1 & 3 `is_sensitive` mask guard | — |
| `REQ-03` | `FR-1.3` | Observation (Dec 7); FDS Q3; FDS/PM Q5–Q6 | — | Sub-System 1 Tech Workload Selector | — |
| `REQ-04` | `FR-1.4` | Observation (Dec 7); FDS Q1, Q4 | — | Sub-System 1 Shift Filter Table | — |
| `REQ-05` | `FR-2.1` | FDS/PM Q5, Q7 | — | Sub-System 2 Mobile Tech Queue | — |
| `REQ-06` | `FR-2.2` | Observation (Dec 7); FDS/PM Q7; PM Q10 | — | Sub-System 2 State Transition Engine | — |
| `REQ-07` | `FR-2.3` | PM Q8, Q9 | — | Sub-System 2 `ticket_audit_log` & timestamp calc | — |
| `REQ-08` | `FR-2.4` | FDS/PM Q6 | — | Sub-System 2 Field Feedback Form | — |
| `REQ-09` | `FR-3.1` | Observation (Dec 7); PM Q10 | — | Sub-System 3 Privacy Access Guard | — |
| `REQ-10` | `FR-3.2` | PM Q8, Q9, Q10 | — | Sub-System 3 Cost & Routine Editor | — |
| `REQ-11` | `FR-3.3` | PM Q8, Q9 | — | Sub-System 3 Chart.js Analytics Dashboard | — |
| `REQ-12` | `FR-3.4` | PM Q8, Q9 | — | Sub-System 3 `openpyxl` Excel Exporter | — |
| `NFR-01` | Performance | Observation (Dec 7) | — | Django ORM indexing & filtered queries | — |
| `NFR-02` | Security | PM Q10; RA 10173 | — | `auth_user`, `user_profile`, Role Middleware | — |
| `NFR-03` | Usability | Observation (Dec 7); FDS/PM Q7 | — | Responsive HTML5/CSS3 Wireframes 1–4 | — |
| `NFR-04` | Recovery | Observation (Dec 7); P1, P5 | — | SQLite/MySQL daily backup & restore script | — |
| `NFR-05` | Integrity | PM Q8, Q9 | — | Atomic DB transactions in State Engine | — |

---

## 6. Beneficiary Review Notes & Baseline Alignment

> Post-draft SRS sign-off with **Ms. Chinemae S. Aldia** (Property Manager) is **pending follow-up confirmation** (not yet reviewed in person due to scheduling/submission timeline). Every requirement in Sections 3–4 remains grounded in the verified **December 7, 2026 on-site observation** and **December 8, 2026 interviews (Appendix C)**, summarized below for her confirmation check:

| Requirement ID | Baseline from Dec 8 Interview / Observation | Design Action / Pending Confirmation Item |
| :--- | :--- | :--- |
| `REQ-02`, `REQ-09`, `NFR-02` | PM Q10: Confidential/sensitive unit records must stay hidden from general front desk view and restricted to the Property Manager. | Masked sensitive category/description from Front Desk and restricted full details to PM (`is_sensitive`); **Pending PM confirmation** on whether Ticket ID, unit/tower, priority, status, and assigned tech are acceptable for Front Desk dispatch view. |
| `REQ-05`, `REQ-06`, `REQ-08` | Observation Dec 7 & FDS/PM Q5–Q7: Technicians were on field duty during Dec 8 visit; PM/FDS confirmed live queue visibility would eliminate paper slips and callbacks. | Designed mobile queue (`Submitted → Assigned → Acknowledged → In Progress → Resolved`) with PM-only `Reopened`/`Cancelled`; **Pending direct technician & PM confirmation** on status button labels and Tower 1–3 signal handling. |
| `REQ-10`, `REQ-11`, `REQ-12` | PM Q8–Q9: Real-time cost and time consumed are hard to track from logbooks; historical date summaries miss context. | Added `maintenance_cost` editor, automatic `ticket_audit_log` duration tracking, date-filtered charts, and `.xlsx` export; **Pending PM confirmation** on final Excel column layout. |
