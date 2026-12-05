# Architecture

Read this when deciding or changing structure: a new project, a new service or module, a new store, a new dependency between parts. Each rule gets an answer in `docs/architecture.md`: kept, and what enforces it; or not kept here, and why.

## Rules that hold unless the document says otherwise

1. Source dependencies point inward: the business rules import nothing from the framework, the database or the screen, and can be tested without them. [Martin Clean Architecture; Cockburn]
2. Processes hold no state between requests. State lives in backing services that are attached by configuration and can be swapped. [12F VI, IV]
3. Capacity grows by adding instances, not by a bigger machine. [12F VIII]
4. Configuration and secrets come from the environment; one build runs in every environment. [12F III, V; ASVS 13.3.1]
5. Input is validated, and permission is decided, at a layer on the server that no caller can go around; the default is to refuse. [ASVS 2.2.2, 8.3.1, 8.2.1; T10 A01]
6. Every call that leaves the process has a timeout. Retries happen in one layer, with capped, randomised backoff, for operations that are safe to repeat. [ABL; SRE Cascading Failures]
7. Every operation that changes something can be received twice without harm. [WA REL04-BP04]
8. The failure of one dependency degrades one function, not the system. [WA REL05-BP01; AZ Bulkhead]
9. Every store is backed up automatically and its restore is tried. [WA REL09-BP04]
10. Each service reports latency, traffic, errors and saturation, writes structured logs as a stream, and answers a health check. [SRE Monitoring Distributed Systems; 12F XI; AZ Health Endpoint Monitoring]
11. Every push is built and tested automatically; a release is identified and can be rolled back. [Fowler ContinuousIntegration; 12F V]
12. Every dependency is declared, pinned and has an owner for its updates. [12F II; Scorecard Pinned-Dependencies; T10 A03]

## Qualities to decide on

For each characteristic of the quality model, the document says whether it matters for this system. Where it does, it gives a number and names the test or measurement that checks it. A quality with no number cannot be kept. [ISO 25010; SRE Service Level Objectives]

- Performance efficiency: response time at a percentile, capacity (users, requests, data size).
- Reliability: availability, what happens when each dependency fails, how fast and to what point data is recovered.
- Security: who the users and attackers are, what data is sensitive, which ASVS level is the target.
- Maintainability: the modules, what each may depend on, how each is tested alone.
- Flexibility: what must scale, what must be replaceable, where it must run.
- Interaction capability: accessibility target (WCAG level), devices, languages.
- Compatibility: the systems it must work with and the contracts between them.
- Functional suitability: covered by `docs/specs/`.
- Safety: only where the system can harm people or property.
