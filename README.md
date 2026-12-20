# RootTrace

> Paste an error, get the likely root cause and a fix, with sources.

🚧 **In development.** Nothing is ready to run yet. This README describes the plan for version 1.

RootTrace helps developers find out why something broke. Paste a Python or Postgres error, and an AI agent will search runbooks and past incidents, check the evidence, and explain the likely cause with a suggested fix. Every answer will link to its sources. When the evidence is weak, it will say so instead of guessing.

## Planned features

- Diagnose pasted Python and Postgres errors
- Cite the runbooks and past incidents behind each answer
- Show each step of the investigation as it happens
- Mask passwords, keys and emails before anything is sent to the LLM
- Include sample incidents to try without your own data

## How it will work

```mermaid
flowchart LR
    A[Paste error] --> B[Mask secrets]
    B --> C[Agent picks a search]
    C --> D[Runbooks and past incidents]
    D --> E{Enough evidence?}
    E -- No, under 5 steps --> C
    E -- No, step limit reached --> G[Not enough evidence]
    E -- Yes --> F[Cause, fix and sources]
```

## Planned tech stack

- **Language:** Python
- **Database:** PostgreSQL with pgvector
- **Retrieval:** hybrid search (keyword and vector) with reranking
- **Interface:** Streamlit

## Roadmap

- [ ] Requirements and design
- [ ] Sample incidents and runbooks
- [ ] Basic RAG with citations
- [ ] Evaluation script
- [ ] Hybrid search and reranking
- [ ] Agent loop
- [ ] Web interface
- [ ] Public demo

## Version 1 targets

- Correct cause in at least 7 of 10 test incidents
- Answer in under 30 seconds

Measured results will be added here once the evaluation is running.

## License

Released under the [MIT License](LICENSE).
