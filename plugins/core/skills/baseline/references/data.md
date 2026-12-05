# Stored data

- Are the rules that must always hold (required, unique, refers to another row, one of a set) constraints in the database, not only checks in the code? [practice]
- When one action writes more than one thing, is it in a transaction? [PG 13.2]
- Do you know the isolation level in use? Under the default (Read Committed) two requests can both pass a check and both write: let a constraint or a lock decide. Under stricter levels the code must retry on a serialization failure. [PG 13.2]
- Can the operation be delivered twice (a retry, a double click, a repeated message)? Then is the second delivery harmless? [WA REL04-BP04; AZ Idempotent Consumer]
- Is there an index for the columns in `WHERE` and join conditions, built without blocking writes on a live table, and no index nothing uses? [PG 11]
- Is a query run once per item of a list where one query would do? [Django select_related]
- Does every query that returns a list have a limit and a unique sort order, with large lists paged by the last-seen key rather than by `OFFSET`? [UTIL No Offset; API4]
- Can the migration run while the old code is still serving, and is there a way back? [practice]
- Sensitive data: is it classified, kept out of URLs and logs, encrypted with an approved cipher where it is stored encrypted, and is its retention decided? [ASVS 14.2.1, 14.2.4, 16.2.5, 11.3.2]
- Are keys, tokens and passwords in a secret store or the environment, never in the code or the repository? [ASVS 13.3.1; 12F III; CS Secrets Management]
- Is the data backed up automatically, and is a restore actually tried on a schedule? [WA REL09-BP04]
- Money as an integer in the smallest unit or a decimal type, with its currency, never floating point; times in UTC? [practice]
