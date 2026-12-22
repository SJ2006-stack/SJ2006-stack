I study mechanical engineering at IIT Delhi and spend most of my time on AI agents. The two overlap more than you'd think: in both, you load the thing until it fails, then work out why.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/tensile-test-dark.png">
  <img src="assets/tensile-test-light.png" width="100%" alt="A stress-strain curve for an AI agent. It holds up in the demo, yields when it takes its first shortcut, peaks when it says it's finished, and snaps when it meets a real user.">
</picture>

<sub><i>Fig. 1. Tensile test of an AI agent. Not to scale.</i></sub>

I'm looking for an internship in AI engineering, applied ML or agent evaluation. Before this I was a research intern at UCL, training models to spot hazards in 6M+ civic reports. I also help run DevClub at IIT Delhi.

[shrianshjaiswal.me](https://shrianshjaiswal.me) / [linkedin](https://www.linkedin.com/in/shriansh-jaiswal-67292a325/) / [me1240194@iitd.ac.in](mailto:me1240194@iitd.ac.in)

### Things I've built

**[Scout](https://github.com/SJ2006-stack/scout)** runs errands on your phone. Talk to it in English, Hindi or Hinglish and it compares groceries, finds something to do this weekend, or fills in a form. It asks before it acts, and the UPI PIN stays yours. [Try it](https://scout.shrianshjaiswal.me).

<p>
  <img src="assets/scout-events.gif" width="31%" alt="Scout listing events in Delhi">
  <img src="assets/scout-grocery.gif" width="31%" alt="Scout comparing a grocery basket across three stores">
</p>

**[SPECTRA](https://github.com/SJ2006-stack/spectra-3gpp)** checks wireless simulation settings against the 3GPP reports they came from. On 519 telecom questions it got 185 exactly right, against 103 for vector RAG. Plain structured search got 184, so the graph wasn't what made the difference. [Demo](https://spectra-live.shrianshjaiswal.me).

**[harbor-safety-envs](https://github.com/SJ2006-stack/harbor-safety-envs)** is five small unfinished programs, each with a tempting shortcut. An agent that takes it scores zero, even if the ticket is done.

**[GTMaxxin](https://github.com/SJ2006-stack/gtmaxxin)** is a hackathon project with [@ilovesounds](https://github.com/ilovesounds) and [@Zopu23](https://github.com/Zopu23): eleven agents that turn a product description into a list of who to sell to, and why.

Smaller ones: [FastFlow](https://github.com/SJ2006-stack/FastFlow) (hold a key, talk, and it types on your Mac), [hn-intelligence-mcp](https://github.com/SJ2006-stack/hn-intelligence-mcp) (Hacker News arguments, filtered for LLMs) and [Ledger](https://github.com/SJ2006-stack/Ledger) (reads invoices, leaves approval to a person).

### Fixes in other people's code

- [selfgraph](https://github.com/hydra-db/selfgraph): [#1668](https://github.com/hydra-db/selfgraph/pull/1668) citation splitting, [#1669](https://github.com/hydra-db/selfgraph/pull/1669) non-finite values, [#1670](https://github.com/hydra-db/selfgraph/pull/1670) router shadowing, [#1736](https://github.com/hydra-db/selfgraph/pull/1736) docs, [#1737](https://github.com/hydra-db/selfgraph/pull/1737) invalid entities
- [hydradb](https://github.com/hydra-db/hydradb): [#457](https://github.com/hydra-db/hydradb/pull/457) when edge batches are safe to retry
- [CoMemor](https://github.com/CoMemor/CoMemor): [#47](https://github.com/CoMemor/CoMemor/pull/47) approval decisions, [#48](https://github.com/CoMemor/CoMemor/pull/48) Windows paths
