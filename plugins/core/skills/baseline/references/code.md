# Code

Read this when the code works, before you call it done. The usual fault is not wrong code but too much of it.

- In this order: it passes its tests, it shows its intention, it has no duplication, it has the fewest elements. [Fowler BeckDesignRules]
- Is anything built for a need nobody has stated: an option, a layer, a parameter that always has the same value? Remove it. [Fowler Yagni]
- Did you look for something in this codebase that already does this before writing it again? [Fowler Refactoring 3: Duplicated Code]
- Do the names say what a thing is, in the domain's words, without being unwieldy? [Fowler Refactoring 3: Mysterious Name; GER Naming]
- Is a function too long to hold in your head, or does it take a long list of parameters? [Fowler Refactoring 3: Long Function, Long Parameter List]
- Is data global, or changed from several places? [Fowler Refactoring 3: Global Data, Mutable Data]
- Are things that change for different reasons kept apart? The sign of failure: business rules mixed with SQL or screen code, and a change here breaking something unrelated. [Martin SOLID: single responsibility]
- Does adding a case mean adding code, not editing `if` chains spread across existing code? [Martin SOLID: open-closed]
- Can every implementation of an interface be used wherever the interface is expected, with no special case for one of them? [Martin SOLID: Liskov substitution]
- Are interfaces small, so that a caller does not depend on methods it never uses? [Martin SOLID: interface segregation]
- Do source dependencies point from detail toward the business rules, never from the rules to the framework, the database or the screen? [Martin SOLID: dependency inversion; Martin Clean Architecture; Cockburn]
- Could a reader understand it quickly, and is it no more general than today's need? [GER Complexity]
- Is there a comment only where the reason cannot be read from the code, and none that repeats what a line does? [GER Comments]
- Does it follow the style guide, and where that is silent, the code around it? [GER Consistency]
- Is state shared between threads or requests reached safely? [GER Functionality; ASVS 15.4.1]
- Is the change one self-contained thing with its tests, with refactoring kept apart from behaviour? About 100 lines is easy to review; 1000 is usually too many. [GER Small CLs]
- Are the documents that describe the changed behaviour updated? [GER Documentation]
- Last: read the whole diff and ask whether it could be half as long and still be clear. Shorter is not the goal where it costs clarity.
