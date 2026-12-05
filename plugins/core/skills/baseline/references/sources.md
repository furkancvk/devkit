# Sources

The lists restate requirements from the works below. The wording is the kit's; the bracket after an item names the requirement or the work it comes from. Where the exact text matters, read the source. Versions were checked on 2026-12-05; when a source publishes a new version, the lists are reviewed against it.

`[practice]` marks the few items that are common practice with no single standard behind them.

| Key | Source | Version |
| --- | --- | --- |
| ASVS n.n.n | OWASP Application Security Verification Standard, requirement number. https://github.com/OWASP/ASVS | 5.0.0 (May 2025) |
| T10 Ann | OWASP Top 10. https://top10.owasp.org/2025/ | 2025 |
| APIn | OWASP API Security Top 10. https://api-security.owasp.org/ | 2023 |
| CS name | OWASP Cheat Sheet Series, the sheet of that name. https://cheatsheetseries.owasp.org/ | as published |
| NIST n.n | NIST SP 800-63B, Digital Identity Guidelines: Authentication. https://pages.nist.gov/800-63-4/sp800-63b.html | Revision 4 |
| CWE-n | CWE Top 25 Most Dangerous Software Weaknesses. https://cwe.mitre.org/top25/ | 2025 |
| WCAG n.n.n | Web Content Accessibility Guidelines, success criterion. https://www.w3.org/TR/WCAG22/ | 2.2 |
| CWV | Core Web Vitals. https://web.dev/articles/vitals | LCP, INP, CLS |
| RFC n | IETF: 5646 Tags for Identifying Languages (BCP 47), 9110 HTTP Semantics, 9111 HTTP Caching, 9457 Problem Details for HTTP APIs. https://www.rfc-editor.org/ | |
| IETF Idempotency-Key draft | draft-ietf-httpapi-idempotency-key-header. https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ | draft 09, not yet an RFC |
| AIP-n | Google API Improvement Proposals. https://google.aip.dev/ | |
| SemVer | Semantic Versioning. https://semver.org/ | 2.0.0 |
| 12F n | The Twelve-Factor App, factor number. https://12factor.net/ | |
| SRE chapter | Google, Site Reliability Engineering, the chapter of that name. https://sre.google/sre-book/table-of-contents/ | |
| ABL | Amazon Builders' Library, "Timeouts, retries, and backoff with jitter". https://aws.amazon.com/builders-library/ | |
| WA id | AWS Well-Architected Framework, best practice id. https://docs.aws.amazon.com/wellarchitected/latest/framework/ | 2026 |
| AZ name | Azure Architecture Center, cloud design pattern of that name. https://learn.microsoft.com/en-us/azure/architecture/patterns/ | |
| PG n | PostgreSQL documentation: 11 Indexes, 13.2 Transaction Isolation. https://www.postgresql.org/docs/current/ | current |
| UTIL No Offset | Markus Winand, Use The Index, Luke. https://use-the-index-luke.com/no-offset | |
| Django select_related | Django QuerySet reference, as the example of the N+1 query problem. https://docs.djangoproject.com/en/stable/ref/models/querysets/ | |
| USE, RED | Brendan Gregg, the USE method, https://www.brendangregg.com/usemethod.html; Tom Wilkie, the RED method, https://grafana.com/blog/the-red-method-how-to-instrument-your-services/ | |
| OTel | OpenTelemetry, signals. https://opentelemetry.io/docs/concepts/signals/ | |
| ISO 25010 | ISO/IEC 25010, product quality model. https://www.iso.org/standard/78176.html | 2023 |
| Martin SOLID | Robert C. Martin, "Solid Relevance". https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html | 2020 |
| Martin Clean Architecture | Robert C. Martin, "The Clean Architecture". https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html | 2012 |
| Cockburn | Alistair Cockburn, "Hexagonal Architecture". https://alistair.cockburn.us/hexagonal-architecture/ | |
| Fowler name | Martin Fowler, the article of that name on martinfowler.com; "Refactoring 3" is chapter 3, Bad Smells in Code, of Refactoring, 2nd edition. https://martinfowler.com/ | |
| Beck Test Desiderata | Kent Beck. https://testdesiderata.com/ | |
| GER section | Google Engineering Practices, "What to look for in a code review" and "Small CLs". https://google.github.io/eng-practices/ | |
| SWE n | Software Engineering at Google, chapter 11 Testing Overview, chapter 12 Unit Testing. https://abseil.io/resources/swe-book | |
| Scorecard name | OpenSSF Scorecard, the check of that name. https://github.com/ossf/scorecard/blob/main/docs/checks.md | |
| SLSA | Supply-chain Levels for Software Artifacts, build track. https://slsa.dev/spec/v1.2/ | 1.2 |
| NNG n or name | Nielsen Norman Group: the 10 usability heuristics by number, or the article of that name. https://www.nngroup.com/articles/ten-usability-heuristics/ | |
| LUX name | Jon Yablonski, Laws of UX, the law of that name. https://lawsofux.com/ | |
| GOVUK name | GOV.UK Design System, the pattern or component of that name. https://design-system.service.gov.uk/ | |
| GDP n | UK Government Design Principles, by number. https://www.gov.uk/guidance/government-design-principles | |
| DTCG | W3C Design Tokens Community Group, Design Tokens Format Module. https://www.designtokens.org/tr/2025.10/format/ | 2025.10, first stable version |
| Spectrum Design Tokens | Adobe Spectrum, Design tokens. https://spectrum.adobe.com/page/design-tokens/ | |
| M3 | Material Design 3: design tokens, type scale, touch targets. https://m3.material.io/ | the site did not render for checking; the 48 dp target is as commonly cited |
| HIG | Apple Human Interface Guidelines. https://developer.apple.com/design/human-interface-guidelines/ | the site did not render for checking; the 44 pt target is as commonly cited |
| Atomic | Brad Frost, Atomic Design, chapter 2. https://atomicdesign.bradfrost.com/chapter-2/ | |
| ReactAria | Adobe React Aria, quality and accessibility; it follows the WAI-ARIA Authoring Practices. https://react-aria.adobe.com/ | |
| RUI title | Adam Wathan and Steve Schoger, Refactoring UI, the chapter of that title. https://refactoringui.com/ | cited by chapter title |
| FD | Anthropic, the frontend-design skill bundled in this kit's `ui` package. https://github.com/anthropics/skills | pinned in THIRD_PARTY.md |
| MDN name | MDN Web Docs, the page of that name. https://developer.mozilla.org/ | |
| Lint | Checks that keep raw values out: stylelint-declaration-strict-value (CSS, Sass), the no-arbitrary-value rule of eslint-plugin-tailwindcss (Tailwind), react-native/no-color-literals (React Native). | |
| LLMnn | OWASP Top 10 for LLM Applications, entry number. https://genai.owasp.org/llm-top-10/ | 2025 |
| Anthropic name | Anthropic documentation, the page of that name (define success criteria, mitigate jailbreaks and prompt injections, prompt caching, handling stop reasons, errors). https://platform.claude.com/docs/ | as published |
| EUAI 50 | Regulation (EU) 2024/1689, the AI Act, Article 50, transparency obligations. https://artificialintelligenceact.eu/article/50/ | applies from 2 August 2026; check the current text for the dates of each paragraph |
| W3C name | W3C Internationalization: the article or note of that name (Character encoding, Declaring language in HTML, Text size in translation, Personal names around the world, Internationalization Best Practices for Spec Developers, Working with Time and Timezones). https://www.w3.org/International/ | notes dated 2026 |
| CLDR | Unicode Common Locale Data Repository: plural rules and locale data. https://cldr.unicode.org/ | 49 |
| UTS35 MessageFormat | Unicode Technical Standard 35, part 9, MessageFormat 2. https://unicode.org/reports/tr35/tr35-messageFormat.html | CLDR 49 |
| UAX15, UTS10 | Unicode Normalization Forms, https://unicode.org/reports/tr15/; Unicode Collation Algorithm, https://www.unicode.org/reports/tr10/ | Unicode 18.0 |
| Unicode FAQ Case Mapping | Unicode FAQ, Case Mapping and Case Folding. https://unicode.org/faq/casemap_charprop.html | |
| ISO 4217 | ISO 4217, currency codes. https://www.iso.org/iso-4217-currency-codes.html | cited by name; the page could not be read for checking |
| Android name | Android developer documentation, the page of that name. https://developer.android.com/ | as published |
| Apple name | Apple developer documentation, the page of that name. https://developer.apple.com/documentation/ | the site did not render for checking |
| MASVS-GROUP-n | OWASP Mobile Application Security Verification Standard, control id. https://mas.owasp.org/MASVS/ | 2.1.0 |
| Mn | OWASP Mobile Top 10, entry number. https://owasp.org/www-project-mobile-top-10/ | 2024 |
| ASRG n | Apple App Store Review Guidelines, guideline number. https://developer.apple.com/app-store/review/guidelines/ | as published |
| Play name | Google Play developer policy and requirements, the page of that name. https://support.google.com/googleplay/android-developer/ | target API 36 since 31 August 2026 |
