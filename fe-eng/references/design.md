# Product-specific design and accessibility

## Before building

- Identify the primary task, first information needed, frequency of use and device. Respect existing brand, design system and supplied references. For new screens, justify density and hierarchy in one sentence grounded in content and context.
- Lay out real headings, long names, numbers, units and errors first. Consider aligned tables or lists for comparison and sequential forms for ordered input. Keep frequent navigation and editing immediately accessible.
- Establish reading order through type size, line height, weight and spacing. Map color to roles such as action and status. Select imagery and icons that communicate information or brand identity.

## Review for generic AI styling

- Try swapping the logo and nouns. If the screen still fits an unrelated product, expose the actual workflow. For delayed shipments, align delay duration, affected orders, owners and next actions for comparison.
- Check whether repeated rounded cards, badges, eyebrow labels, gradients, glow, icons and uniform three-column sections clarify grouping, state or identity. Remove decoration without a purpose. Preserve intentional styles that suit the product.
- Avoid invented metrics, fake endorsements, dead controls and filler marketing copy. Label examples clearly. Use motion to convey cause and context and respect reduced motion preferences.

## Review the actual result

For new or redesigned screens, inspect representative rendered states at narrow and wide widths when possible. Identify the first decision a user can make, what content supports it and which existing pattern or component was reused. Revise a generic layout if decoration competes with the task. A delivery exception list, for example, should let an operator locate the next delayed order and act without interpreting decorative summary cards. Recheck the result after changes. If rendering is unavailable, distinguish source review from verified visual quality.

## Browser review

- At a glance, identify the primary information and action. At normal size, inspect alignment, wrapping and contrast. Test localized text including Korean, long identifiers, large numbers, missing values, zoom, touch and virtual keyboards.
- For WCAG 2.2 AA, check contrast of 4.5:1 for ordinary text, 3:1 for large text and 3:1 for required non-text boundaries and states where applicable. Check 24×24 CSS pixel targets or applicable exceptions such as spacing. Test reflow at 320 CSS pixels, allowing necessary two-dimensional content.
- Prefer native semantics. Verify accessible names, headings, logical keyboard order and visible unobscured focus. Check modal entry, containment, dismissal and focus return. Associate errors with inputs and convey status beyond color. Automated checks alone cannot establish compliance.

See [Anthropic frontend design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md), [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [WAI patterns](https://www.w3.org/WAI/ARIA/apg/patterns/).
