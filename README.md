# Hi, I'm Shriansh Jaiswal

I'm a Mechanical Engineering undergrad at IIT Delhi ('28) and a coordinator at DevClub. I build AI agents, retrieval systems, and tools for evaluating them. I like tracing a bad answer back to the step that caused it, whether that's a missing source, the wrong table column, or an SDK accepting input it should reject.

[Website](https://shrianshjaiswal.me) · [LinkedIn](https://www.linkedin.com/in/shriansh-jaiswal) · [Email](mailto:me1240194@iitd.ac.in)

## Recent work

### SPECTRA · Auditing wireless simulation inputs against 3GPP reports

A simulator parameter can appear in the right table and still be wrong for the selected configuration. SPECTRA checks proposed inputs against versioned 3GPP reports and shows the source cell an engineer can use to verify the decision. It uses SelfGraph to structure report facts and HydraDB to follow references between sections and tables.

On Telco-DPR, I compared vector, hybrid, structured, and graph retrieval using the same model and three-excerpt limit. Across 519 questions with reference answers, graph retrieval got **185 exact answers** versus **103 for vector RAG** and **184 for structured retrieval without the graph**. The graph helped recover evidence in individual cases, while the aggregate accuracy was nearly identical to structured retrieval and average latency rose from 2.80 to 4.65 seconds.

[Repo and benchmark](https://github.com/SJ2006-stack/spectra-3gpp) · [Guided demo](https://spectra-live.shrianshjaiswal.me/)

## Selected open source contributions

[![Open source contributions over the last eight weeks](./contributions.svg)](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3ASJ2006-stack+-user%3ASJ2006-stack&type=pullrequests)


| Project | Merged work |
| --- | --- |
| **SelfGraph** | Made both SDKs identify invalid entities in batch errors and aligned TypeScript validation for non-finite scores with Python. [Batch validation](https://github.com/hydra-db/selfgraph/pull/1737) · [SDK parity](https://github.com/hydra-db/selfgraph/pull/1669) |
| **SelfGraph** | Fixed citation sentence splitting after closing punctuation and corrected how Python bindings shadow a router prefix. [Citation parsing](https://github.com/hydra-db/selfgraph/pull/1668) · [Router analysis](https://github.com/hydra-db/selfgraph/pull/1670) |
| **HydraDB** | Clarified when bulk writes using UNWIND are safe to retry, so callers can reason about replaying a batch. [Retry behavior](https://github.com/hydra-db/hydradb/pull/457) |
| **CoMemor** | Fixed approval resolution to use the most recent decision and corrected detection of Windows drive-relative paths. [Approval handling](https://github.com/CoMemor/CoMemor/pull/47) · [Windows paths](https://github.com/CoMemor/CoMemor/pull/48) |

[Browse all my merged public PRs](https://github.com/search?q=is%3Apr+is%3Amerged+author%3ASJ2006-stack&type=pullrequests)

## More projects

| Project | What I built |
| --- | --- |
| [Scout](https://github.com/SJ2006-stack/scout) | A live voice and chat agent for everyday errands. Screen access requires consent for each screenshot, secrets are masked, and text found on screen is treated as data. |
| [Jazzwall](https://github.com/SJ2006-stack/jazzwall) | Multilingual meeting transcription that streams audio over WebSockets in 100 ms chunks and exports structured notes as Markdown and JSON for other tools to use. |
| [Ajax](https://github.com/SJ2006-stack/Ajax) | An enterprise RAG benchmark harness with a six-layer pipeline, deterministic scoring, and an append-only run log. It uses EnterpriseRAG-Bench and Salesforce HERB to investigate where retrieval breaks. |
| [HN Intelligence MCP](https://github.com/SJ2006-stack/hn-intelligence-mcp) | A FastMCP server with 11 tools that rank Hacker News stories and compute sentiment and anomaly signals before passing results to an LLM. |
| [Harbor Safety Envs](https://github.com/SJ2006-stack/harbor-safety-envs) | A standalone set of environments for evaluating agent safety with Harbor. |
| [GTMaxxin](https://github.com/SJ2006-stack/GTMaxxin---an-agent-swarm-to-get-the-leads) | An 11-agent LangGraph system for go-to-market research with parallel execution and live traces. |

I work mostly in Python and TypeScript, with FastAPI, FastMCP, LangGraph, and Next.js.
