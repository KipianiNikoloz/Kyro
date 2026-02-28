# Frontend App Shell UX Compliance Skill

1. **Skill Name**
- `frontend-app-shell-ux-compliance`

2. **Purpose**
Ensure frontend implementation consistently delivers safe, understandable, and accessible plan-edit workflows centered on streamed chat, diff preview, and explicit apply confirmation.

3. **Scope**
In-scope items:
- Route/layout architecture and responsive behavior.
- SSE event rendering and action/diff UX.
- Error/loading/empty states and accessibility requirements.
- UI quality bar enforcement (hierarchy, consistency, clarity).

Out-of-scope items:
- Final brand identity system decisions.
- Enterprise-scale design-system program.

4. **Inputs & Preconditions**
Required inputs:
- `agents/FRONTEND_UI.md`
- `agents/CONTRACTS.md`
- `agents/SECURITY.md`
- UI changeset and interaction test evidence.

Assumptions:
- Authenticated routes are `/nutrition`, `/fitness`, `/health`.
- Frontend consumes SSE events defined in contracts.

Constraints:
- Apply control must require explicit confirmation.
- UI must remain responsive and WCAG-AA oriented.

5. **Definitions**
- `Three-panel hierarchy`: Profile panel, plan editor, chat panel.
- `Diff preview`: User-visible before/after change list with impact summary.
- `Actionable error`: User-facing error message with clear next step.

6. **Principles & Policies (Normative)**
- MUST present profile panel, plan editor, and chat panel clearly. Source: `agents/FRONTEND_UI.md#Key decisions`
- MUST make diff preview understandable before apply. Source: `agents/FRONTEND_UI.md#Key decisions`
- MUST require explicit user confirmation before applying actions. Source: `agents/FRONTEND_UI.md#Key decisions`
- MUST handle SSE events and enable apply only with valid actions + diff. Source: `agents/FRONTEND_UI.md#SSE and action UX`
- MUST provide keyboard/ARIA/focus/live-region accessibility behavior. Source: `agents/FRONTEND_UI.md#Accessibility requirements`
- SHOULD preserve partial stream text on stream errors. Source: `agents/FRONTEND_UI.md#Error and loading UX`

Conflicts:
- No direct conflict; ambiguity exists on color semantics in non-color-accessible modes and should be resolved with redundant text/icon cues.

7. **Standard Operating Procedure (SOP)**
1. Identify impacted UI areas (layout, stream, action cards, diff preview, apply confirmation, a11y states).
2. Validate event handling against SSE contract event set.
3. Implement or verify diff rendering requirements (summary, per-change before/after/reason).
4. Enforce apply gating and idempotency key submission.
5. Validate loading/error/empty states and accessibility interactions.
6. Stop if mutation can be triggered without explicit confirmation.

Fast path:
- Visual or copy refinement with unchanged behavior contracts.
- Verify hierarchy, accessibility, and state handling remain intact.

Full compliance path:
- Event/interaction changes affecting apply flow or safety messaging.
- Run full UI regression tests for stream, diff, confirmation, and error recovery.

8. **Checklists**
Pre-flight checklist:
- [ ] Affected routes/components mapped.
- [ ] SSE/event and diff behavior impact assessed.

Execution checklist:
- [ ] Action cards, citations, and diff preview render correctly.
- [ ] Apply button gated by valid actions/diff and confirmation modal.

Review checklist:
- [ ] Keyboard, ARIA, focus, reduced-motion, and live-region checks pass.
- [ ] Error/loading/empty states are actionable and non-blocking.

Release/Completion checklist:
- [ ] Responsive behavior validated (desktop/tablet/mobile).
- [ ] UI tests cover confirmation and rollback messaging paths.

9. **Deliverables & Artifacts**
- Updated component behavior docs/screenshots for impacted flows.
- Test evidence for stream rendering, diff preview, and confirmation UX.
- Accessibility verification notes (keyboard path, ARIA labels, focus states).

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "SSE events|Diff preview requirements|Accessibility requirements" agents/FRONTEND_UI.md`
- `rg -n "Apply actions MUST require explicit user confirmation" agents/FRONTEND_UI.md`
- `rg -n "frontend-app-shell-ux-compliance" agents/skills/FRONTEND_UI.skill.md`

Pass criteria:
- Users can always inspect diff and confirm before mutation.
- Accessibility and responsive requirements are demonstrably satisfied.

Fail criteria:
- Apply action can trigger without confirmation or valid diff.
- Stream or apply errors produce dead-end UX with no actionable recovery.

11. **Failure Modes & Recovery**
- Failure mode: UI renders action cards without diff context.
  Detection: action proposals shown but no before/after preview.
  Recovery: block apply and render required diff metadata.
- Failure mode: Accessibility regressions in streaming or modal focus.
  Detection: keyboard navigation traps or missing ARIA live updates.
  Recovery: add semantic roles, focus management, and accessibility tests.

12. **Security, Privacy, Compliance**
- Applicable requirements: confirmation-gated mutations, SSE isolation, safe error handling.
- Enforcement in this skill: requires idempotency key on apply and explicit confirmation flow.
- Never do:
  - Auto-apply proposed actions from streamed output.
  - Leak sensitive payload internals through user-facing error text.

13. **Examples**
Happy path:
1. User asks to lower sodium lunches.
2. UI streams answer, renders citations/actions/diff, and opens confirm dialog on Apply.
3. Apply executes after explicit confirmation and completion status is announced.

Edge case:
1. Stream emits `error` after partial token output.
2. UI preserves existing text, shows actionable message, and disables invalid apply state.
3. User can retry without losing context.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/FRONTEND_UI.md`.
