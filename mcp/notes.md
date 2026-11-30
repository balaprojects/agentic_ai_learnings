Agentic System lets the model choose the next action based on the goal and the results it sees. For LLM, memory is external, long-term memory comes from the application storing and retrieving information.
MCP toolkit provides 3 core primitives, action-oriented tools, read-only resources and reusable prompts. MCP Lifecycle has 3 phases that makes the communication between client and server consistent. 
	1. Initialisation: It ensures both the client and server are compatible. 
	2. Operation: This continues until one of the either decides to end the conversation.
	3. Shutdown: Termination mechanism depends on the transport being used.


In MCP architecture, software components taken one of the three main roles,
	1. Host	: Central environment that manages user sessions, security.
	2. Client	: Component that reasons about tasks, makes MCP requests, handle responses.
	3. Server	: Exposes capabilities like resources, tools and prompts.

MCP Prompts lets the server provide reusable instruction to the model. Prompts control the model behaviour.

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
