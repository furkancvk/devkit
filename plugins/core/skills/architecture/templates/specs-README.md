# Specs

What this system does, stated so that it can be checked. One file per capability (`auth.md`, `billing.md`), describing behaviour as it is on the main branch today. How the system is built is in `docs/architecture.md`; why is in `docs/adr/`.

## Format

```markdown
# <Capability>

<Two sentences: what this capability is for and who uses it.>

## Requirements

### AUTH-1: <short name>

The system SHALL <one observable behaviour>.

- WHEN <situation> THEN <what can be observed>
- WHEN <the failing or edge situation> THEN <what can be observed>

Tests: `<test file or test name that proves this>`
```

- An ID is the capability's prefix and a number. It never changes and is never reused, also after the requirement is removed.
- A requirement states behaviour someone outside the code can observe. Class names, table names and library choices do not belong here.
- A requirement that takes input names the failing cases too: the blank value, the whitespace-only value, the too-long value, the malformed one, the duplicate. A requirement that needs a permission names who is refused.
- Every scenario is something a test can check. The tests that prove a requirement carry its ID in their name or in a comment, so `grep AUTH-1` finds both.
- Keep a file short enough to read in one sitting; split a capability that outgrows that.

## How a spec changes

1. **Design.** The design document for the work has a "Spec changes" section: the requirements it adds, changes and removes, by ID, written in the format above. Approving the design approves those changes.
2. **Build.** The tests for an added or changed requirement are written first and carry its ID.
3. **Same pull request.** The pull request that changes the behaviour also changes the file here. After the merge this folder is true again, and the design and plan documents are deleted.

Small work that changes no behaviour (a refactor, a typo, a dependency bump) touches nothing here.

## When spec and code disagree

One of them is wrong. Do not quietly follow either: say which one you think is wrong and why, and fix that one.

<!-- kit:file r1: this file belongs to the kit. Do not edit it here; change it in the kit and run `devkit sync`. -->
