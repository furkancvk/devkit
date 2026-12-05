# Authentication and permissions

## Signing in

- Is this the framework's or the identity provider's sign-in, not a hand-written one, with a second factor available? [CS Authentication; ASVS 6.3.3]
- Passwords: at least 8 characters, 15 where the password is the only factor; at least 64 accepted; any characters including spaces and Unicode; no composition rules; no forced periodic change? [ASVS 6.2.1, 6.2.5, 6.2.9; NIST 3.1.1.2]
- Is a new password checked against a list of common and breached passwords? [ASVS 6.2.4; NIST 3.1.1.2]
- Is the password verified exactly as received, and do paste and password managers work? [ASVS 6.2.8, 6.2.7; WCAG 3.3.8]
- Is it stored with Argon2id (at least 19 MiB memory, 2 iterations, parallelism 1), or scrypt (N=2^17, r=8, p=1), through a maintained library? bcrypt (work factor 10 or more, 72-byte limit) only for legacy systems; PBKDF2-HMAC-SHA256 with 600,000 iterations only where FIPS is required. [CS Password Storage; ASVS 11.4.2]
- No default accounts, no password hints or secret questions, and initial passwords and codes that are random and expire quickly? [ASVS 6.3.2, 6.4.2, 6.4.1]
- Are attempts limited per account, not only per address, on sign-in, sign-up, reset and code entry? [ASVS 6.3.1; CS Authentication]
- Do sign-in and reset answer with the same message, status and timing whether or not the account exists? [CS Authentication; CS Forgot Password]
- Reset links: random, single use, expiring, never the password itself by email, no automatic sign-in afterwards, and the option to end other sessions? [CS Forgot Password; ASVS 7.4.3]

## Sessions and tokens

- Is the session token random (128 bits or more), checked on the server, and replaced by a new one at sign-in? [ASVS 7.2.3, 7.2.1, 7.2.4]
- Do sign-out and expiry end the session on the server, and does disabling an account end all its sessions? Are the idle and absolute time limits decided and written down? [ASVS 7.4.1, 7.4.2, 7.3.1, 7.3.2]
- Session cookies: `Secure`, `HttpOnly`, `SameSite`, and the `__Host-` prefix? [ASVS 3.3.1, 3.3.2, 3.3.4]
- Are requests that change state protected against cross-site request forgery, and does no GET change state? [CS CSRF; CWE-352]
- Signed tokens: signature checked first, algorithm from an allow-list (never `none`), validity period checked? [ASVS 9.1.1, 9.1.2, 9.2.1]
- Is every external connection over TLS, with HSTS? [ASVS 12.2.1, 3.4.1]

## Permissions

- Is every function restricted to callers with an explicit permission, and is the default "refuse"? [ASVS 8.2.1; CS Authorization; T10 A01]
- Does every access to a record check that this caller may touch this record? Try it with another user's id. [ASVS 8.2.2; API1; CWE-862]
- Is permission decided on the server, in one place the handlers call, never by hiding something in the client? [ASVS 8.3.1; API5]
- Are the rules (who may do what to which data) written down? [ASVS 8.1.1]
- Does a response hold only the fields this caller may see? [ASVS 15.3.1; API3]
- Are sign-ins and refused requests logged, without the credentials? [ASVS 16.3.1, 16.3.2, 16.2.5]
- Is there a test that a signed-out caller is refused, and one that a signed-in caller is refused another user's record? [CS Authorization]
