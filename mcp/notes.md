### What is an agentic system?
Agentic System lets the model choose the next action based on the goal and the results it sees. For LLM, memory is external, long-term memory comes from the application storing and retrieving information.

### MCP
MCP toolkit provides 3 core primitives, 
- action-oriented tools, 
- read-only resources and 
- reusable prompts. 

MCP Lifecycle has 3 phases that makes the communication between client and server stateful and reliable. 
- Initialisation: Client sends `initialize` the server replies with its capabilities and protocol version then the client confirms.
- Operation: Requests, responses and notifications flow back and forth while the session stays open.
- Shutdown: The transport closes the session rather than MCP using dedicated shutdown messages.

Handling the unexpected: Errors and Timeouts
- Protocol level problems return JSON-RPC errors with a code and message while tool execution failures return normal result with isError: true.
- Client should set request timeout and send cancellation notifications when a request is no longer needed.

```
MCP is designed for agentic workflow with runtime capability discovery,
a shared vocabulary of tools, resources and prompts,
and JSON RPC messages carried over stdio or streamable HTTP transports.
``` 

In MCP architecture, software components taken one of the three main roles,
- Host		: Central environment that manages user sessions, security.
- Client	: Component that reasons about tasks, makes MCP requests, handle responses.
- Server	: Exposes capabilities like resources, tools and prompts.

### Prompts
- MCP Prompts lets the server provide reusable instruction to the model. Prompts control the model behaviour.
- User can trigger reusable workflows instead of writing long instructions every time. Tools are agent initiated actions, while prompts are user initiated templates that server returns and the client sends to the model.
- Prompt turns repeated tasks into discoverable, structured workflows that improve usability and orchestration.

### Resources
- MCP resources are discoverable read-only datasources that a server can expose.
- Think of resources as files on agent's virtual desk.

Below is sequence of tasks for MCP client creation,
Part 1: Build the chain for the LLM w/ tools to take the prompt.
	1. Create the LLM using langchain lib.
	2. Use MCPAdapter to connect MCP server(s) and get the tools.
	3. Bind the tools to LLM.
	4. Create Prompt using the PromptTemplate.
	5. Now build a chain using the prompt and llm.
Part 2: Building graph
	1. Build the graph using langraph's StateGraph with state in format MessagesState.
	2. Build the chat node using the chain in above part and invoking it with messages in state.
	3. Build the ToolNode using the langgraph's built-in and provide it the tools.
	4. Nodes connect the nodes using edges. 
	5. Compile the graph using checkpointer to preserve conversation.
Part 3: Invoke the graph
	1. Call the graph built in above part with the user message and config which has the thread-id property set that helps in identifying the session.

MCP Elicitation is a client side primitive that allows MCP server to pause the execution mid-task and request structured data from user through the client. For elicitation to work, client advertises its elicitation capability.
There are 2 modes of elicitation,
	1. Form mode - for non-sensitive information
	2. URL mode - for sensitive info like access token, user credentials, API keys. The server provides URL and the client opens in a secure browser context, data never passes through the client.
Every elicitation request, regardless of mode results in one of the three responses,
	1. accept
	2. decline
	3. cancel
Ensure security aspects are taken care while designing elicitation.

MCP makes the agentic system more powerful but also makes it more exposed because tools, resources and metadata all become possible attack surfaces. The biggest risk are prompt injection, tool poisioning, rug pull attacks and overbroad permissions. 

MCP (Model Context Protocol)
MCP is a protocol that standardizes connection to external applications.
It provides a protocol to discover tools and exchange structured request and response. Tools extend LLM capabilities. 
