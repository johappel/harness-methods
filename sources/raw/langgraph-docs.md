# Rohauszug – LangGraph overview

- Original: https://docs.langchain.com/oss/python/langgraph/overview
- Abgerufen: 2026-12-20
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen, Links und Codeblöcke entfernt; Wortlaut und Zeichensetzung beibehalten

## definition

> LangGraph is a low-level orchestration framework and runtime for long-running, stateful agents. You define workflows as graphs of shared state, nodes, and edges, and can mix deterministic steps with LLM-driven steps in the same graph.

## scope

> LangGraph focuses on orchestration capabilities such as durable execution, streaming, and human-in-the-loop. It does not prescribe prompts or agent architecture.

## when

> Use LangGraph when you need explicit control over state and control flow.

## primitives

> LangGraph provides the runtime primitives for stateful, long-running workflows. It does not abstract prompts or force a fixed agent architecture.

## capabilities

> Deterministic and agentic steps: Combine hand-coded nodes with model-driven nodes in one graph.

> Persistence: Checkpoint state and resume after failures or pauses.

> Human-in-the-loop: Pause execution, inspect or edit state, then continue.
