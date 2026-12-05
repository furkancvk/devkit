# Running it

- Is everything that differs between environments (addresses, credentials, switches) read from the environment, so the same build runs everywhere? [12F III, V]
- Are secrets in a secret store, absent from code, images, build output and logs? Is debug mode off in production, and source-control metadata unreachable? [ASVS 13.3.1, 13.4.2, 13.4.1; CS Secrets Management]
- Are development, staging and production as alike as they can be: same backing services, same versions? [12F X]
- Does the application write its logs as a stream of structured events to standard output, leaving routing and storage to the platform? [12F XI; CS Logging]
- Do the logs record sign-ins, refused requests and validation failures, with timestamps in UTC, and never passwords, tokens, keys or card data? Is logged text protected against forged entries? [CS Logging; ASVS 16.3.1, 16.3.2, 16.2.5]
- For each service: latency, traffic, errors and saturation measured, with failed requests timed separately from successful ones? [SRE Monitoring Distributed Systems; RED]
- Can one request be followed across services (traces, metrics and logs that share an identifier)? [OTel]
- Is there a stated objective for what users experience, below 100%, with the room it leaves used deliberately? [SRE Service Level Objectives]
- Do alerts fire on symptoms users feel, and only when someone must act? [SRE Monitoring Distributed Systems]
- Does every push build and test itself automatically, in about ten minutes, and is a broken build fixed before anything else? [Fowler ContinuousIntegration]
- Is a release an identified, unchangeable thing that can be rolled back? [12F V]
- Are one-off tasks (a migration, a data fix) scripts in the repository, run in the same environment as the application? [12F XII]
