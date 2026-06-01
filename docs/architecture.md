# Architecture

## Layers

1. API Layer (FastAPI)
2. Service Layer
3. Agent Layer
4. Graph Layer (LangGraph)
5. Tool Layer (MCP Registry)

## Request Flow

Client -> FastAPI -> Service -> Agent -> LangGraph -> MCP Tools -> Response
