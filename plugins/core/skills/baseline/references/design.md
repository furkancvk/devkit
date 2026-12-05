# Visual design and the theme

Read `docs/design.md` first where the repository has one.

## One theme

- Is there exactly one file that holds every visual value (colour, type, space, radius, shadow, motion), in a format tools can read? [DTCG]
- Is it layered: raw values (`blue-600`), roles that point at them (`accent`, `text-muted`), and values for a single component only where needed, with components using roles? [Spectrum Design Tokens; M3 tokens]
- Can the look be changed (dark mode, another brand) by changing role values alone, with no component edited? [Spectrum Design Tokens]
- Is there no raw colour, size, font or duration in any component or screen, and does a check fail when one appears? [Lint]
- Is type set from a scale with named roles, and space from a fixed set of steps, not chosen per element? [M3 type scale; RUI Establish a type scale, Establish a spacing and sizing system]
- Are the colours and their shades decided up front and few? [RUI Define your shades up front, Limit your choices]

## Readable by everyone

- Does text have a contrast of at least 4.5:1 (3:1 for large text), and do controls and their states have 3:1 against what is next to them? [WCAG 1.4.3, 1.4.11]
- Is there no grey text on a coloured background? [RUI Don't use grey text on colored backgrounds]
- Does the layout survive a line height of 1.5 and wider letter and word spacing, and are lines under 80 characters? [WCAG 1.4.12; FD]
- Do headings and labels say what they introduce, with the structure in the markup and not only in the styling? [WCAG 2.4.6, 1.3.1]
- Is motion used only to show what changed, and is it removed for people who ask for reduced motion? [FD; MDN prefers-reduced-motion; WCAG 2.3.3]

## Components

- Is a screen assembled from components, small parts composed into larger ones, with no styles of its own? [Atomic]
- Does each component bring its own accessibility: name, role, keyboard, focus? [ReactAria; WCAG 4.1.2]
- Does each interactive component define its states: hover, pressed, focus, and disabled, loading and error where they apply? [ReactAria; practice]
- When something almost fits, is a variant added to the component instead of a styled copy? [NNG 4; Fowler Refactoring 3: Duplicated Code]
- Was it tried with real content: a long name, a long list, nothing? [Atomic]

## A point of view, not a template

- Does the look come from the subject (its world, its materials, its vocabulary), and was that written down before anything was built? [FD]
- On each screen, is it obvious what matters most, with one element that carries the character and the rest quiet? [RUI Hierarchy is Everything; FD]
- Is it free of the treatments that appear whatever the subject, unless the brief asks for them: identical rounded cards with one soft shadow, gradient washes, an all-caps label above every heading, one accented word in a headline, a fade-up on every section? [FD]
- Do the words name things as users know them, do buttons say what will happen, and does an action keep one name through the whole flow? [FD; NNG 2]
- Did you look at it at phone and desktop width before calling it done? [FD]
