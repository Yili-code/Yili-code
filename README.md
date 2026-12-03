<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/systems/hero-dark.svg">
  <img alt="YiLi · Backend systems and product engineering" src="./assets/systems/hero-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://yili-code.github.io/"><img alt="Portfolio" src="./assets/systems/portfolio-badge.svg" width="138"></a>
  <a href="https://www.linkedin.com/in/%E5%BC%B5%E5%A3%B9%E7%90%86/"><img alt="LinkedIn" src="./assets/systems/linkedin-badge.svg" width="138"></a>
  <a href="mailto:yili.code@gmail.com"><img alt="Email" src="./assets/systems/email-badge.svg" width="138"></a>
</p>

**I build reliable backend systems for everyday decisions.** I’m a computer science student at National Taiwan Ocean University. I build tools that turn noisy inputs into timely action. I work on the parts that keep them useful after launch: persistent state, failure recovery, and reliable delivery.

---

## Projects

<p>
<a href="https://github.com/Yili-code/Crypto-Flash"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/systems/crypto-flash-dark.svg">
  <img alt="Crypto Flash: Turn high-volume market updates into timely Telegram context." src="./assets/systems/crypto-flash-light.svg" width="49%">
</picture></a>
<a href="https://github.com/Yili-code/WelfareBridge"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/systems/welfarebridge-dark.svg">
  <img alt="WelfareBridge: Help people find Taiwanese welfare programs and see why they may qualify." src="./assets/systems/welfarebridge-light.svg" width="49%">
</picture></a>
</p>

<p>
<a href="https://github.com/Yili-code/Chronos"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/systems/chronos-dark.svg">
  <img alt="Chronos: Turn natural-language tasks and deadlines into a usable plan." src="./assets/systems/chronos-light.svg" width="49%">
</picture></a>
<a href="https://github.com/Yili-code/cleargraph"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/systems/cleargraph-dark.svg">
  <img alt="ClearGraph: Simplify group debts while respecting settlement limits." src="./assets/systems/cleargraph-light.svg" width="49%">
</picture></a>
</p>

<p>
<a href="https://github.com/Yili-code/Mnemosyne"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/systems/mnemosyne-dark.svg">
  <img alt="Mnemosyne: Bring new vocabulary back when it is time to recall it." src="./assets/systems/mnemosyne-light.svg" width="49%">
</picture></a>
</p>

<details>
<summary>Project descriptions and evidence</summary>

**[Crypto Flash](https://github.com/Yili-code/Crypto-Flash)** · Operating case study

Turn high-volume market updates into timely Telegram context. Bounded queues, WebSocket recovery, and rate-limit retries. The pipeline reconnects stalled streams and keeps delivery limits separate from ingestion. Telegram output includes alerts and digests, with a searchable view of recent context.

**Evidence.** The repository includes output screenshots and an operating case study. [See Telegram output](https://github.com/Yili-code/Crypto-Flash/blob/main/docs/demo.md)

**[WelfareBridge](https://github.com/Yili-code/WelfareBridge)** · Team project

Help people find Taiwanese welfare programs and see why they may qualify. Official-source ingestion, rule-based matching, and source references. A Next.js interface and FastAPI backend combine searchable official records with eligibility rules. Known, missing, and uncertain conditions remain distinct, so users can inspect the reason and check the original notice.

**Evidence.** The public integration log documents backend and browser tests from September 2026. [Read the integration test notes](https://github.com/Yili-code/WelfareBridge/blob/main/docs/integration-verification.md)

**[Chronos](https://github.com/Yili-code/Chronos)** · Self-hosted · in development

Turn natural-language tasks and deadlines into a usable plan. Telegram task input, persistent state, and deadline-based planning. Chronos accepts tasks from Telegram, stores state across sessions, and helps work backward from deadlines to break down larger assignments. The repository documents the dashboard, deployment options, and local checks.

**Evidence.** The repository documents local setup and verification. [See setup and verification](https://github.com/Yili-code/Chronos#文件與驗證)

**[ClearGraph](https://github.com/Yili-code/cleargraph)** · Devnet-oriented prototype

Simplify group debts while respecting settlement limits. Capacity-constrained graph optimization and multi-party transaction signing. The solver reduces overlapping obligations within settlement constraints. A local signing demo binds the parties to one transaction message and preserves an unresolved state without a finalized chain receipt.

**Evidence.** The repository records solver tests and an offline signed-transaction demo. [Read the solver and signing test record](https://github.com/Yili-code/cleargraph/blob/main/evidence-validation.txt)

**[Mnemosyne](https://github.com/Yili-code/Mnemosyne)** · Owner-only alpha

Bring new vocabulary back when it is time to recall it. Structured flashcards and recall-graded spaced repetition. The bot turns a word into a structured Traditional Chinese flashcard and schedules later prompts from the learner’s recall grade. Its case study documents card generation, storage, and the review loop.

**Evidence.** The repository includes screenshots from the deployed owner-only workflow. [See the deployed workflow screenshots](https://github.com/Yili-code/Mnemosyne#product-flow)

</details>

## Experience

| Context | Work |
| :-- | :-- |
| **National Taiwan Ocean University** | B.S. studies in Computer Science |
| **Independent projects** | Python services, Telegram automation, and applications that handle persistent state and scheduled delivery |
| **Team project** | WelfareBridge, an official-source welfare search and eligibility guide |

## Open source

- [Apache Airflow PR #77554](https://github.com/apache/airflow/pull/77554) · A UI fix for task instance notes after navigation. Open for review.

- [XERJ Corpus Hub](https://hub.xerj.org/contributors/Yili-code) · Crypto Flash was selected as a reference implementation and is publicly indexed with attribution.

## Toolkit

- **Backend** · Python, FastAPI, asyncio, WebSockets
- **Data** · SQLite, Firestore
- **Delivery and verification** · Telegram Bot API, Docker, GitHub Actions, pytest

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yili-code/Yili-code/output/snake-dark.svg">
  <img alt="Animated snake tracing public GitHub contributions" src="https://raw.githubusercontent.com/Yili-code/Yili-code/output/snake-light.svg" width="100%">
</picture>

[View contributions on GitHub](https://github.com/Yili-code#js-contribution-activity)
