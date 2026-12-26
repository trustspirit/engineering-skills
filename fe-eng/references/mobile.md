# Mobile UX with Toss Design System references

Use this guide for mobile screens, touch interactions, responsive flows and embedded web views. Adapt the patterns to the product's brand, language, accessibility needs and platform conventions. Keep the existing design system and components where they fit. Referencing Toss does not require installing TDS or adopting Toss branding.

## Design the flow

- Start with the user's decision. Put the information needed to make it near the action. For a payment, show the recipient, amount and applicable fees before confirmation. For a list, expose the rows and useful controls immediately. A persistent action is optional.
- Use familiar words and short, consistent labels. Name the actual effect of each action. Distinguish reviewing an order from placing it. In Korean, match the product's speech level and check line breaks with realistic names and amounts. State what went wrong and how to recover while preserving input.
- Make the primary action easy to reach. A bottom action suits a long form when it remains visible without hiding content. Keep alternatives and cancellation discoverable. Avoid promotional interruptions on entry, obstructing Back, or steering users through ambiguous labels.
- Use a bottom sheet for a focused choice that benefits from retaining page context. Prefer a dedicated screen for complex editing or a multi-step task. For modal sheets, provide an accessible name, move and contain focus, support dismissal and restore focus to the opener. Give users a visible alternative to gestures.
- Reuse [shared components](components.md) for fields, list rows, sheets and actions. Keep feature policy and request state in the owning flow. Use spacing, type and alignment to show hierarchy. Check [product-specific design](design.md) for decorative repetition.

## Verify the mobile interaction

1. Inspect narrow and larger supported viewports with realistic content, enlarged text and long localized labels. Check touch spacing, safe areas, system navigation and the final scrollable item.
2. Open the software keyboard on the last field. Verify the field, inline error and action remain reachable. Check that the layout recovers after keyboard dismissal. Avoid competing fixed footers and duplicated safe-area padding.
3. Exercise Back, cancel, retry, rapid taps, slow responses and lost acknowledgments where applicable. Distinguish pending, success, failure and uncertain outcomes. Do not let a visual loading state imply that a server-side effect is safe to repeat.
4. Verify screen-reader order and focus return where supported. Report the actual browser, device or simulator checked. Separate responsive preview results from physical-device or host-app verification.

## Select the right reference

Use [TDS Mobile](https://tossmini-docs.toss.im/tds-mobile/), [bottom actions](https://tossmini-docs.toss.im/tds-mobile/components/BottomCTA/check-first/), [bottom sheets](https://tossmini-docs.toss.im/tds-mobile/components/bottom-sheet/) and [Toss UX writing](https://toss.im/tossfeed/article/uxwriter-interview) as design references.

For Apps in Toss mini apps, consult the current [official UI/UX guide](https://developers-apps-in-toss.toss.im/design/consumer-ux-guide.md) and applicable platform requirements. For TDS implementations, verify the installed package, host runtime and component API using [capability checks](../../sw-eng/references/stacks.md). If links move, use the [developer documentation index](https://developers-apps-in-toss.toss.im/llms.txt). When offline, rely on local components and tests and flag unverified platform compliance.
