# GTM Competitive Intelligence Agent

**Project:** AI-Assisted Product Marketing & GTM Workflow (2026)  
**Platforms & Tools:** Claude Pro (Projects, Artifacts, Skills), Markdown  
**Focus Area:** B2B Cybersecurity SaaS (Hoxhunt, KnowBe4, SoSafe)

## Overview
A reusable, structured AI workflow built to automate competitive positioning and Go-To-Market (GTM) analysis in the B2B cybersecurity market. The project replaces manual, time-consuming competitor research with a repeatable prompt architecture designed to turn public product and pricing data into an actionable one-page **GTM Insight Brief**.

## Workflow Architecture & Features
- **Claude Project Setup (Instructions + Knowledge):** Configured a dedicated workspace combining permanent GTM strategist instructions with public homepage and pricing data from three competitors (Hoxhunt, KnowBe4, and SoSafe).
- **Reusable Skill (`kilpailija-analyysi`):** Packaged the workflow as a repeatable skill allowing quick iteration by swapping only key inputs (competitors, own product, target buyer, decision context, and allowed sources).
- **Structured Output (GTM Insight Brief):** Produces a standardized one-page report covering:
  1. One-sentence value propositions and key differentiators
  2. Comparison table (messaging, pricing model, ideal customer profile)
  3. Top 3 market gaps and positioning opportunities
  4. Common buyer objections with draft responses
  5. Discovery questions for sales conversations

## Guardrails & Quality Assurance (Human-in-the-Loop)
- **Strict Fact Boundaries:** Instructed the model to rely exclusively on provided source texts. Any missing pricing, feature, or certification must be flagged as `[TARKISTA – ei lähdetekstissä]` instead of guessing.
- **Hallucination Checks:** Implemented a source-verification step to ensure identified "market gaps" reflect actual product differences rather than missing source material.
- **Human Review:** All outputs remain draft briefs requiring human verification before being used in sales or marketing.

## Included Files
- `system-prompt.md` – The final reusable instructions and fact-boundary guardrails *(to be added)*.
- `example-brief.md` – A sample GTM Insight Brief generated from public data *(to be added)*.
