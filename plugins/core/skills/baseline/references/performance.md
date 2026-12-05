# Performance and scale

- Is there a number to meet (a response time at a percentile, a load to carry), chosen from what users need rather than from what the system does today? [SRE Service Level Objectives]
- Did you measure before changing anything, and do you look at the distribution (the 99th percentile), not the average? [SRE Monitoring Distributed Systems]
- Do the processes keep no state of their own between requests, with everything shared held in a backing service, so that capacity is added by adding instances? [12F VI, VIII, IV]
- A cache: is it clear when an entry stops being true and who removes it, and does the system still work, slower, when the cache is empty? [WA PERF03-BP05; AZ Cache-Aside]
- Is slow work (email, export, a call to a slow service) done outside the request, through a queue? [AZ Queue-Based Load Leveling]
- Queries: an index for what is filtered and joined, no query per item of a list, large lists paged by key. See `data.md`. [PG 11; UTIL No Offset]
- Is anything unbounded: a list without a limit, a loop of remote calls, a payload, a number of parallel tasks? [API4]
- Pages: largest content painted within 2.5 s, response to interaction within 200 ms, layout shift 0.1 or less, at the 75th percentile of real visits? [CWV]
- For a resource that may run out (CPU, memory, connections, disk): do you know its utilisation, its saturation and its errors? [USE]
- Was it tested under the expected load and under a sudden spike before real users arrived? [SRE Cascading Failures; WA REL12]
