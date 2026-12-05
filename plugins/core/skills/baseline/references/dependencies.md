# Dependencies

- Is every dependency declared and pinned by a lock file, with nothing relied on that merely happens to be installed? [12F II; Scorecard Pinned-Dependencies]
- Before adding one: is it maintained, is its licence acceptable, does it have known vulnerabilities, and could the standard library or something already installed do the job? [Scorecard Maintained, License, Vulnerabilities; T10 A03]
- Is there a tool that proposes updates, and a stated time within which a vulnerable version is replaced? [Scorecard Dependency-Update-Tool; ASVS 15.1.1, 15.2.1]
- In CI: are third-party actions pinned, tokens given the least permission, and no untrusted input run as a command? [Scorecard Pinned-Dependencies, Token-Permissions, Dangerous-Workflow]
- Are there no built binaries committed to the repository? [Scorecard Binary-Artifacts]
- If you publish something others depend on: does its version follow semantic versioning, and does the build record how it was made? [SemVer; SLSA Build L1]
