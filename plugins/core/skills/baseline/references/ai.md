# Features built on a language model

For a product that calls a model: a chat, a summary, an agent with tools, search over documents.

- Is everything the model reads that the product did not write (a user's text, a document, a web page, a tool's result) treated as data, kept apart from the instructions, and unable to change what the model is allowed to do? [LLM01; Anthropic Mitigate jailbreaks]
- Is the model's output treated like input from an untrusted user: checked against a schema in code, encoded for where it lands, never placed in a query, a command or a page as it came? [LLM05]
- Does the model have only the tools this feature needs, none of them open-ended like a shell, each with the least permission? [LLM06]
- Is permission decided in the system a tool calls, for the user who asked, and not by the prompt? [LLM06]
- Does a person approve an action that costs money or cannot be undone? [LLM01; LLM06]
- Is the prompt free of keys, secrets and other users' data, and is every rule that must hold enforced in code outside the model, on the assumption that the system prompt can leak? [LLM07; LLM02]
- Does retrieval return only what the asking user may see, with each customer's data kept apart in the store? [LLM08]
- Is only the data the feature needs sent to the model provider? [LLM02]
- Are there limits on input size, output length, requests per user and time per request, so that one user cannot run up the bill or stall the service? [LLM10]
- Before shipping: are the success criteria written as something measurable, with a test set that includes the awkward cases, and is it run again whenever the prompt or the model changes? [Anthropic Define success criteria]
- Did someone try to make it misbehave, including through text hidden in a document or a page it reads? [Anthropic Mitigate jailbreaks; LLM01]
- Does the code handle a refusal (it arrives as a successful response), an answer cut off at the length limit, a rate limit with its wait time, an overloaded provider and a stream that fails halfway, and does the product still work, with less, when the model does not answer? [Anthropic Handling stop reasons; Anthropic Errors; LLM10]
- Is the part of the prompt that does not change cached, and is the model the cheapest one that passes the test set? [Anthropic Prompt caching; practice]
- Where a wrong answer matters: is the answer grounded in sources the user can check, and is the user told it can be wrong? [LLM09]
- Are users told they are dealing with an AI system, and is generated content marked as such where the law requires it? [EUAI 50]
- Is the model version pinned, and were the terms of the model, and of any third-party model or data set, read? [LLM03]
- Are prompts and answers logged for debugging without secrets or personal data in them? [LLM02; ASVS 16.2.5]
- The rest of the product still applies: `auth.md`, `input.md`, `reliability.md`.
