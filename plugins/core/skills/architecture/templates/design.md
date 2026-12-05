# Design

<Two sentences: who uses this interface, and what it must make easy for them.>

How the interface looks and behaves, decided once so that every screen is the same product. Read this before any work on the interface. How the system is built is in `docs/architecture.md`; what it does is in `docs/specs/`.

## Direction

- Subject and audience: <what this is, who looks at it, in what situation>
- Character: <three words it is>, and <three words it is not>
- Taken from: <two or three real things from the subject's own world (a product, a printed form, a tool, a place) and what is borrowed from each>
- The one thing people should remember: <a single element; everything around it stays quiet>
- Avoided on purpose: <the default looks this product will not have, named>

## Theme

Every visual value lives in one file: `<path to the theme file>`. Components use its names and never a raw colour, size, font, radius, shadow or duration. Enforced by: `<lint rule or check>`.

The file has three layers. A value is changed in the lowest layer that expresses the change.

1. Raw values: the palette, the type sizes, the spacing steps. Named for what they are (`blue-600`, `space-4`).
2. Roles: what a value is for (`surface`, `text-muted`, `accent`, `danger`, `border`). Each role has a light and a dark value. Components use only this layer and the next.
3. Component values, only where a component needs its own (`button-padding`).

- Colour: <the roles, and the pairs whose contrast is checked>
- Type: <the families and what each is for; the scale>
- Space: <the steps>
- Radius, shadow, motion: <the few values allowed>

## Components

Where they live: `<path>`. A screen is assembled from them; it does not carry styles of its own.

- A component takes its look from the theme and its content from its caller. It does not know which screen it is on.
- It defines every state it can be in: default, hover, focus, active, disabled, loading, error, empty.
- It is accessible by itself: name, role, keyboard, focus. The screen does not have to add it.
- A new variant is added to the component. A copy with one thing changed is not a new component.

| Component | What it is for |
| --- | --- |
| `<Button>` | <one line> |

## Flows

- <How this product handles the things every flow has: the one main action per screen, forms and their errors, loading, nothing-to-show, confirmation of something that cannot be undone.>

## Not decided yet

- <An open question and what it blocks>
