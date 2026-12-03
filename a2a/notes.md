# A2A

It is a common communication layer for agent-to-agent collaboration.

- <b>Protocols reduce chaos</b>: They standardise how agents communicate, so teams don't build on-off integrations.
- <b>A2A is open and vendor-neutral</b>: different agents, languages and frameworks can interoperate.
- <b>It uses familiar web technologies</b>:HTTP, JSON-RPC and Server sent events for streaming.
- <b>Agents share agent card</b>: this advertises what agents can do and what it requires.
- <b>Tasks have a lifecycle</b>: a client sends a request, the agent works on it, streams updates and returns the artifact.
- <b>Security is built-in</b>: authentication and authorization options like OAuth, API keys and mTLS are supported.
- <b>A2A supports more than text</b>: files and structured data can also be exchanged.
- SDK is easy to install.

## Key components of A2A

- <b>Agent Cards</b> for discoverability, <b>messages</b> for individual exchanges, <b>tasks</b> for long running work, and <b>artifacts</b> for final outputs.
- Agent Card: a JSON document that advertises an agent's identity, endpoint, capabilities and skills.
- Agent Skill: describes one thing that an agent can do, including name, description, tags, examples.
- Messages: a single turn in the conversation, containing a role, ID and content parts.
- Parts: the content inside the messages; can be TextPart, FilePart or DataPart.
- Tasks: used when work is not immediate. they have lifecycle like in-progress, input-required, auth-required, completed, failed, cancelled.
- Artifacts: the final results produced by the task such a text, files or structured data.
