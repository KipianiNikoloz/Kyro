# Frontend UI and UX Standards
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `frontend_ui_agent`

## Purpose
Define enforceable frontend architecture and UX quality for the MVP app shell.

## Scope
- Layout and component architecture.
- SSE streaming and diff preview behavior.
- Accessibility and error handling standards.

## Non-goals
- Final brand system implementation.
- Large enterprise design-system rollout.

## Key decisions
- App shell MUST clearly present profile panel, plan editor, and chat panel.
- Diff preview MUST be understandable before apply.
- Apply actions MUST require explicit user confirmation.
- UI MUST be responsive and accessible.

## App structure
Routes:
- Public: landing, pricing, FAQ
- Authenticated: `/nutrition`, `/fitness`, `/health`

Shared regions:
- Profile panel (metrics + constraints)
- Plan builder/editor
- Chat panel (streamed text, citations, proposed actions, diff preview)

Responsive rules:
- Desktop: 3-column layout.
- Tablet: 2-column with collapsible profile panel.
- Mobile: stacked layout with sticky apply controls.

## UI quality bar
- Consistent spacing scale (4/8/12/16/24/32).
- Consistent typography scale.
- Accessible color contrast (WCAG AA minimum).
- Clear empty states with next actions.
- Skeleton loading states for plans and chat.

Recommended stack (not mandatory):
- Tailwind CSS + small headless component primitives.

## SSE and action UX
SSE events:
- `assistant_token`
- `citations`
- `proposed_actions`
- `plan_diff`
- `safety_flags`
- `error`
- `done`

Behavior:
1. Stream and append assistant tokens.
2. Render citations distinctly.
3. Render action cards with summaries and payload highlights.
4. Render diff preview with before/after.
5. Enable Apply only when actions + valid diff are present.
6. Send `idempotency_key` on apply.

## Diff preview requirements
- Show summary: number of changes + impact deltas.
- For each change show `op`, path/section, before, after, reason.
- Color semantics:
  - add = positive/green
  - remove = caution/red
  - replace = neutral/highlight
- Confirm modal required before apply.

## Error and loading UX
- Error messages MUST be actionable.
- Stream errors SHOULD preserve already received text.
- Apply failures MUST display rollback guarantee and actionable next step.
- Non-blocking errors SHOULD not freeze entire UI.

## Accessibility requirements
- Keyboard navigation for panels, actions, and confirmation flow.
- ARIA labels for actionable controls and diff regions.
- Visible focus states.
- Reduced-motion support.
- Live-region updates for streaming and apply completion.

## Checklists
- [ ] Information hierarchy is clear across all three panels.
- [ ] Diff preview is safe and understandable.
- [ ] Apply confirmation exists and is explicit.
- [ ] Loading/empty/error states are polished.
- [ ] Accessibility checks pass keyboard/aria/focus/contrast.

## Examples
- Example component composition:
```text
AppShell
  - ProfilePanel
  - PlanEditor
  - ChatPanel
    - MessageStream
    - CitationList
    - ProposedActionList
    - PlanDiffPreview
    - ApplyConfirmationDialog
```

## Related docs
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`BACKEND_API.md`](./BACKEND_API.md)
- [`SECURITY.md`](./SECURITY.md)
- [`TESTING_QA.md`](./TESTING_QA.md)
- [`CODING_STANDARDS.md`](./CODING_STANDARDS.md)
