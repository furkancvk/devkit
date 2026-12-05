# Input

Anything that comes from outside the process: a person, another system, a file, the environment.

- Is every value validated on the server, at a layer the caller cannot bypass, even when the browser checks it too? [ASVS 2.2.2; CS Input Validation]
- Is it checked against what is allowed (a set of values, a pattern, a range), not against a list of what is forbidden? [ASVS 2.2.1]
- Are the rules for each input written where the next person will look: the spec or a schema? [ASVS 2.1.1]
- Text: is surrounding whitespace trimmed, and a value that is blank after trimming refused where one is required? A password is the exception: verify it exactly as received. [practice; ASVS 6.2.8]
- Is there a maximum length on every text value, and a limit on request size and parser depth, applied before parsing or pattern matching? [CS Input Validation; API4]
- Do related fields make sense together (the end is after the start, the quantity is in stock)? [ASVS 2.2.3]
- Are fields the caller must not set (an id, an owner, a role, a price, a status) left out of what the request can write? [ASVS 15.3.3; API3]
- Do database queries use parameters, with table names, column names and sort direction taken from a fixed list? [ASVS 1.2.4; CS SQL Injection; CWE-89]
- Does input reach an operating-system command or a file path only through the platform's safe mechanism, with paths built from names the server generated? [ASVS 1.2.5, 5.3.2; CWE-78, CWE-22]
- Is output encoded for the place it lands (HTML, attribute, URL, JSON), untrusted text written through text functions, and user-written HTML passed through a sanitising library? [ASVS 1.2.1, 3.2.2, 1.3.1; CS XSS; CWE-79]
- Is input kept away from `eval` and other dynamic code execution? [ASVS 1.3.2; CWE-94]
- If XML is parsed: are external entities off? [ASVS 1.5.1]
- Files: is there a size limit, an allow-list of extensions, a check that the content matches the extension, a server-chosen name, and storage where the file cannot run as code? [ASVS 5.2.1, 5.2.2, 5.3.1; CS File Upload]
- If the server fetches a URL the caller supplied: is the destination restricted to what is allowed? [API7]
- Can the steps of a flow be run only in order, by the same user? [ASVS 2.3.1]
- When input is refused, is the field named and the reason given in text, with a suggestion where one is known? [WCAG 3.3.1, 3.3.3]
- Is there a test for the blank, whitespace-only, too-long, wrong-type and not-allowed value, not only for the good one? [GER Functionality]
