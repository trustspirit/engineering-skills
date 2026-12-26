# React

- Keep rendering pure. Derive values during render and handle user actions in events. Use effects for external synchronization and clean up previous subscriptions and requests on dependency changes and unmount.
- Place state in the smallest scope that needs it. Use stable data identities for keys. Test input preservation after reordering and insertion, and reset user-specific state on account changes.
- Check cleanup during repeated development-mode execution. Measure production builds. Profile expensive subtrees and subscription scope before introducing memoization or global state.

Compare installed React, renderer, framework and compiler settings with [versioned documentation](https://react.dev/versions), [React rules](https://react.dev/reference/rules) and [effect guidance](https://react.dev/learn/you-might-not-need-an-effect).
