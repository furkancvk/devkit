# Reliability

What happens when something this code depends on is slow, down, or answers twice.

- Does every call to another service, a database or a queue have a timeout, for connecting and for the request? [ABL Timeouts; SRE Cascading Failures]
- Is the caller's remaining time passed down, so that work stops when nobody is waiting for it any more? [SRE Cascading Failures]
- Retries: only for failures that may pass, only for operations safe to repeat, at most about three attempts, with a growing wait that is capped and randomised? [ABL Retries; SRE Handling Overload]
- Is the retry in one layer only? Three retries in each of five layers multiply the load on the last one by 243. [ABL Retries]
- Is there a ceiling on retries as a share of all requests (Google uses 10%)? [SRE Handling Overload]
- Is every operation that changes something safe to receive twice? A timeout does not prove it did not happen. [WA REL04-BP04; ABL]
- Under more load than it can serve, does the system refuse the excess quickly (a 503, a bounded queue) instead of slowing down for everyone? [SRE Cascading Failures]
- Is there a limit per client, so that one caller cannot use everything? [AZ Throttling; API4]
- When a dependency fails, does the core function still work with stale or partial data, and is that path simple and tested? [WA REL05-BP01; ASVS 16.5.2]
- Is a failing dependency isolated so that it cannot take the rest down: its own pool, calls stopped while it is failing? [AZ Bulkhead, Circuit Breaker]
- Is slow or bursty work put on a queue, with consumers that can run in parallel and receive a message twice? [AZ Queue-Based Load Leveling, Competing Consumers, Idempotent Consumer]
- Does the process start fast and, when told to stop, finish the work in flight before exiting? [12F IX]
- Is there an endpoint that tells an outside monitor whether the service can do its job? [AZ Health Endpoint Monitoring]
- Do timers and periodic jobs have random spread, so they do not all fire together? [ABL Jitter]
- Has it been loaded until it breaks, by ramp and by spike, and did it shed load rather than fall over? [SRE Cascading Failures; WA REL12]
