# Endpoints

- Do the methods mean what HTTP says: GET changes nothing, PUT and DELETE can be repeated with the same result? [RFC 9110 9.2.1, 9.2.2]
- Can a request that creates or pays be repeated safely by a client that did not see the answer, by a key the client sends? [AIP-155; IETF Idempotency-Key draft]
- Do errors come in one format across the API, such as problem details (`type`, `title`, `status`, `detail`, `instance`)? [RFC 9457; AIP-193]
- Does an unexpected error return a generic message, with no stack trace, query or key in it? [ASVS 16.5.1]
- When a check itself fails, is the operation refused rather than let through? [ASVS 16.5.3; T10 A10]
- Is every list paged, with a capped page size and an opaque token for the next page? [AIP-158]
- Are there limits on request rate, body size and the cost of one call? [API4; ASVS 2.4.1]
- Does a change keep current callers working? Adding a field or a method is compatible; removing, renaming or changing a type is not and needs a new major version. [AIP-180, AIP-185; SemVer]
- Does every response carry the `Content-Type` of what it actually holds? [ASVS 4.1.1]
- Is a response with personal data marked so that shared caches do not keep it (`no-store` or `private`)? [RFC 9111]
- Is data that comes back from another service's API treated as untrusted input? [API10]
- Is every endpoint and version listed somewhere, and are old ones switched off? [API9]
- Who may call it: see `auth.md`. What it accepts: see `input.md`. What it does when a dependency is slow: see `reliability.md`.
