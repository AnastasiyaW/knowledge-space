---
title: "Model Context Protocol"
category: "projects"
date: 2026-12-07
tags: ["model-context-protocol", "project"]
aliases: ["Model Context Protocol"]
---

# Model Context Protocol

Model Context Protocol is an open protocol for developers who connect AI hosts to external tools, resources, prompts and services.

**Development line:** project:model-context-protocol · thread model-context-protocol  
**Last event:** 2026-12-07 · 3 dated since 2026-05-21 · **Researched:** 2026-12-08 · confidence: high

## What it is

MCP connects an AI host to external systems through clients and servers. It runs locally over stdio or remotely over Streamable HTTP.

- Versioned JSON-RPC messages
- Capability discovery
- Authorization integration

MCP standardizes the integration interface, not an application's access-control policy. Use it when one AI application must work with several external systems and you do not want to maintain a custom connector for each.

## Development line

- **2026-05-21 — Model Context Protocol update.** The release candidate announced the coming stateless core, extensions framework, Tasks, MCP Apps, authorization changes and a formal deprecation policy. It warned that the final revision would contain breaking changes.
- **2026-08-22 — Model Context Protocol update.** The roadmap named further work after the stateless release: agentic messaging, HTTP-native transport hardening, agent identity, improved primitives and SDK developer experience.
- **2026-12-07 — MCP specification 2026-07-28 makes the protocol stateless.** The specification dated 2026-07-28, released in July 2026, replaced the bidirectional stateful connection, with its handshake and sessions, by a stateless design. Each request carries protocol version, client identity and capabilities, so MCP servers can run behind a load balancer.
  - The 2026-07-28 release removed both the initialize/initialized exchange and the Mcp-Session-Id header. Each request carries protocol version, client identity and capabilities in \_meta. server/discover is optional. A request can reach any server instance behind a round-robin load balancer. The release also added MRTR, routable HTTP headers, cache hints, authorization hardening and a formal extensions framework. (2026-07-28) — <https://blog.modelcontextprotocol.io/posts/2026-07-28/>

## What changed

The current 2026-07-28 revision moves MCP from a connection-oriented protocol to request/response operation. Protocol sessions and initialization are gone. Requests carry version and client metadata, and discovery is optional. Explicit application handles replace hidden protocol state.

## How to use this

1. Pick an official SDK, build the smallest useful server with tools, resources or prompts, and connect it to the host application you intend to use.
  — <https://py.sdk.modelcontextprotocol.io/get-started/>
2. Run the server locally in MCP Inspector, and test its tool calls with an in-memory client before you deploy.
  — <https://py.sdk.modelcontextprotocol.io/get-started/>
3. For a remote 2026-07-28 server, serve each Streamable HTTP request independently. Include the current protocol version and client metadata in every request.
  — <https://blog.modelcontextprotocol.io/posts/2026-07-28/>
4. To support both protocol eras, use an SDK migration path that picks the correct wire behavior and rejects version-mismatched requests.
  — <https://ts.sdk.modelcontextprotocol.io/v2/migration/support-2026-07-28>

## Best practices

- Keep application state explicit. Return a server-minted handle from one tool call and require it as an ordinary argument in later calls, instead of relying on a transport session.
  — <https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/>
- Test server behavior locally with the Inspector and an in-memory client before you connect a real host or deploy an HTTP endpoint.
  — <https://py.sdk.modelcontextprotocol.io/get-started/>
- For OAuth deployments, validate the issuer and keep the issuer binding with stored credentials. Handle insufficient scopes by reauthorizing or returning an explicit error.
  — <https://ts.sdk.modelcontextprotocol.io/v2/migration/support-2026-07-28>
- Do not start new implementations on deprecated Roots, Sampling, Logging or legacy HTTP\+SSE behavior. Plan the migration within the stated deprecation window.
  — <https://blog.modelcontextprotocol.io/posts/2026-07-28/>

## What practitioners say

- One practitioner reported that stateless deployment made horizontal scaling simpler. Log grouping and rate limits that used Mcp-Session-Id had to move to user- or request-based keys, and legacy handling stayed for older clients. (2026-12-08)
  — <https://www.reddit.com/r/mcp/comments/1yawo8d/mcp_going_stateless_was_honestly_one_of_the_best/>

## Superseded by this

- Protocol-level sessions, the Mcp-Session-Id header and the initialize/initialized handshake are no longer the modern MCP lifecycle.
  — <https://blog.modelcontextprotocol.io/posts/2026-07-28/>
- Experimental core Tasks APIs are superseded by the io.modelcontextprotocol/tasks extension lifecycle.
  — <https://blog.modelcontextprotocol.io/posts/2026-07-28/>
- Dynamic Client Registration is no longer the preferred way to register a client. Client ID Metadata Documents are preferred, and DCR remains available for compatibility.
  — <https://blog.modelcontextprotocol.io/posts/2026-07-28/>

## Still unknown

- The supplied Habr article was not inspected independently. Official release material does confirm its central claim.
- SDK support for the 2026-07-28 revision differs by language, version and feature. Check your SDK's conformance and migration notes before deploying.

## Sources

| source | title | read |
|---|---|---|
| https://blog.modelcontextprotocol.io/posts/2026-07-28/ | The 2026-07-28 Specification | 2026-12-08 |
| https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/ | The 2026-07-28 MCP Specification Release Candidate | 2026-12-08 |
| https://blog.modelcontextprotocol.io/posts/mcp-roadmap/ | The New MCP Roadmap | 2026-12-08 |
| https://py.sdk.modelcontextprotocol.io/get-started/ | Get started - MCP Python SDK | 2026-12-08 |
| https://ts.sdk.modelcontextprotocol.io/v2/migration/support-2026-07-28 | Supporting protocol revision 2026-07-28 \| MCP TypeScript SDK | 2026-12-08 |
| https://mcpcn.com/specification/ | 模型上下文协议规范 – MCP 中文站（Model Context Protocol 中文） | 2026-12-08 |
| https://www.reddit.com/r/mcp/comments/1yawo8d/mcp_going_stateless_was_honestly_one_of_the_best/ | MCP going stateless was honestly one of the best things to happen to this ecosystem | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:model-context-protocol, thread model-context-protocol, 3 dated events 2026-05-21 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. The dated "Superseded by this" entries are the authority for what is obsolete.
