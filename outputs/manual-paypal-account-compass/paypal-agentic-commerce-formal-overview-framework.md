# PayPal Agentic Commerce - Formal Account Compass Text Framework

Updated: May 6, 2026  
Audience: NVIDIA internal account planning  
Status: Draft framework from supplied source documents; unsupported fields are intentionally left blank or marked as gaps.

## Source Register

| Source | Type | How Used | Confidence Notes |
|---|---|---|---|
| `PayPal_Account_Compass.html` | Existing account compass | Primary structure, operating narrative, Team-of-Four contacts, workload map, risks, action items | Treat as internal account material; some claims need source reconciliation before external use |
| `POR_PayPal Agentic AI_17Sept25.docx` | POR | Baseline problem statement, goals, requirements, roles, KPIs | Direct source for Sept. 2025 POR only |
| `PayPal Agentic Commerce Recap_13Oct25.pptx` | Recap deck | D2HQ execution timeline, product-discovery-agent architecture, benchmark table, AI Factory proposal | Conflicts with HTML on benchmark scores and model status |
| `NVL72_AIFactory_Updated.pptx` | AI Factory proposal | GB300 and Vera Rubin workload allocations, training/inference sizing, Dynamo value prop | Proposal/sizing content; final purchase, pricing, and roadmap status not confirmed |
| PayPal official agentic commerce page | Public web | Public validation that PayPal is building agentic commerce across AI surfaces and Store Sync | Official PayPal source |
| PayPal Apr. 29, 2026 reorganization release | Public web | Corporate priority context: checkout, Venmo, payment services/crypto, AI simplification | Official PayPal source |
| PayPal Beyond 2026 agenda | Public web | Confirms Srini Venkatesan + Jane Polak Scowcroft session on Apr. 15, 2026 | Event agenda source; not a transcript |

## 01. Executive Summary

PayPal's internal Agentic Commerce priority appears to be moving from a proof-of-concept and sprint model into a platform-scale operating model. The core working thesis across the supplied materials is that PayPal wants to create a white-label agentic commerce platform that can connect merchant catalogs, product discovery, payment orchestration, personalization, risk, and fulfillment into a single conversational shopping service.

The NVIDIA opportunity is anchored on three connected motions: first, replacing or reducing dependence on cloud-hosted GPT-4o for the product discovery agent with a fine-tuned Nemotron/NIM path; second, sizing an AI Factory to support foundation-model training, agentic inference, speech, fraud/risk, recommendation, and R&D workloads; and third, turning the PayPal work into a repeatable enterprise agentic commerce blueprint.

The strongest source-backed priorities are Agentic Commerce, Product Discovery, AI Factory, NVAIE/NIM, speech/ASR, synthetic data generation, and merchant-facing AI infrastructure. The biggest unresolved items are final benchmark reconciliation, confirmed production status, current infrastructure footprint, final workload roadmap, purchase timing, and named owners for several workstreams.

## 02. Account At A Glance

| Area | Source-Backed Detail | Gap / Caveat |
|---|---|---|
| Account segment | FSI / AI Factory in existing HTML compass | Confirm if this is still the active internal segmentation |
| Primary initiative | Agentic Commerce Services / white-label commerce agents | Need PayPal-approved official initiative name |
| Primary workload | Product Discovery Agent / Oslo Super Agent | "Oslo in full production" appears in HTML; needs confirmation from PayPal or production runbook |
| Primary model motion | Replace or reduce GPT-4o dependence with OSS/Nemotron Ultra/Nano path | Recap deck and HTML conflict on champion score/status |
| NVAIE motion | 683-license expansion, 3 years, $6.8M at 40% discount via Arrow/NECC per HTML | Procurement status needs current SFDC/procurement confirmation |
| AI Factory motion | GB300 NVL72 phase-one range appears in HTML as $8M-$40M | Pricing and final configuration not confirmed |
| Vera Rubin motion | Next-generation NVL72 workload projection in attached AI Factory deck | Timing, pricing, and customer commitment not confirmed |

## 03. PayPal Internal Priorities We Are Working Against

### Priority 1 - Agentic Commerce Services Platform

PayPal's stated vision in the recap deck is that businesses can embed intelligent, white-label commerce agents directly into their own websites, apps, and ecosystems. The POR frames this as a library of white-labeled NIMs connecting PayPal commerce services including Honey, OMS, and inventory/catalog generation.

Supported workstreams:

- Conversational shopping agent
- Product discovery agent
- Merchant catalog awareness
- Store Sync / catalog surface readiness
- Payment orchestration
- Recommendation and personalization
- White-label merchant deployment model

Missing information:

- Official PayPal platform name and launch timeline
- Merchant rollout plan by segment
- Production-readiness checklist
- Exact ownership map across Agentic Commerce, Merchant Services, and AI platform teams

### Priority 2 - Product Discovery Agent Optimization

The recap deck identifies the Product Discovery Agent as responsible for pre-purchase exploration, including query understanding, expansion, formulation, semantic SKU proposals, catalog search, ranking, explanation, and evaluation.

Supported architecture elements:

- Orchestrator LLM
- Query understanding, expansion, and formulation
- Retrieval engine
- Catalog search engine
- Ranking and explanation LLM
- LLM evaluator
- Semantic ID-based SKU proposal
- Fine-tuning LLM for catalog awareness

Benchmark status requiring reconciliation:

| Metric | Oct. Recap Deck | Existing HTML Compass | Reconciliation Needed |
|---|---:|---:|---|
| GPT-4o baseline quality | 3.18 / 5 | 4.19 / 5 | Confirm benchmark version and challenge set |
| Fine-tuned / champion quality | 2.49 / 5 | 3.97 / 5 | Confirm SFT vs DPO, date, and production model |
| Overall agent latency | 2.3s for Nemotron path | 2.3s for champion | Aligned directionally |
| Retrieval latency | 1.6s for Nemotron path | 1.6s for champion | Aligned directionally |
| Monthly GPU cost | $1.8K vs $3.3K baseline | $1.8K vs $3.3K baseline | Aligned directionally |

Do not use the stronger quality-score claim externally until benchmark lineage is confirmed.

### Priority 3 - Open Model / Nemotron / NIM Path

The POR states PayPal was starting with replacing ChatGPT-4o with OSS LLMs, specifically Nemotron Ultra / Nano. The recap deck states NVIDIA built a NeMo fine-tuning pipeline during a two-week sprint and trained LoRA variants. The HTML compass states a Nemotron+DPO champion moved into Oslo production, but that claim needs confirmation because the recap deck appears earlier and less mature.

Source-backed requirements from POR:

- 88% GPT-level performance
- Internal benchmark performance at 88%
- 4-second end-to-end latency, with 3 seconds as stretch in the POR KPI section
- 1,000 queries/second throughput
- Identify benchmarks
- Determine failures across tool calling, accuracy, and latency
- Improve via SFT, SDG, data curation, semantic deduplication, quality filtering, and training loop

Missing information:

- Current accepted benchmark set
- Production champion model name and checkpoint
- Whether DPO is approved for production
- Target quality threshold vs GPT-4o
- Confirmed cost model for NIM vs cloud model baseline

### Priority 4 - AI Factory For Full-Pipeline Agentic Commerce

The AI Factory materials position dedicated NVIDIA infrastructure as a way to accelerate the full PayPal Agentic Commerce pipeline: foundation-model training, commerce inference, fraud/risk backfill, recommendation, speech, R&D, and inference overrun.

GB300 NVL72 proposal highlights:

- Workload allocation in updated deck: PayPal FMs 72 GPUs, LLMs for OpenAI / Perplexity / Grok 36 GPUs, R&D 20 GPUs, Fraud + Risk ML backfill 8 GPUs, Commerce Inference 4 GPUs, Inference Over-Run 4 GPUs.
- GB300 Blackwell Ultra uplift is stated as 1.9x over B200.
- One GB300 NVL72 rack is stated as completing the 300B-token 8B-model project in approximately 20.2 hours.
- Complete GB300 training configuration in updated deck: 16 racks / 2 SUs / 1,152 GPUs, approximately 66.0M 8B tokens/sec, approximately 10.15 hours for 70B training scenario.
- Complete GB300 inference configuration: 16 racks / 2 SUs / 1,152 GPUs, approximately 6.72M tokens/sec and approximately 134,400 concurrent agents.

Missing information:

- Which training scenarios are committed vs exploratory
- Target training cadence
- Actual cloud burn and current GPU infrastructure
- Final GB300 pricing
- Whether PayPal prefers GB300 phase one, Vera Rubin roadmap, or hybrid staging

### Priority 5 - Vera Rubin AI Factory Roadmap

The attached `NVL72_AIFactory_Updated.pptx` includes a Vera Rubin NVL72 workload projection for PayPal's next-generation dedicated AI infrastructure.

Vera Rubin workload projection:

| Workload Bucket | Allocated GPUs |
|---|---:|
| PayPal foundation models | 576 |
| LLMs for OpenAI / Perplexity / Grok | 144 |
| R&D | 144 |
| Fraud + Risk ML backfill | 36 |
| Commerce Inference for customers | 72 |
| Inference Over-Run | 36 |

Recommendation framing:

- Treat Vera Rubin as the next-generation capacity path for PayPal's full agentic commerce platform, not as a replacement for all immediate GB300 decisions.
- Use Vera Rubin to show how PayPal scales from initial Agentic Commerce / Product Discovery workloads into foundation models, customer inference, fraud/risk backfill, speech, and R&D at platform scale.
- Keep any cost, date, or procurement recommendation blank until pricing, availability, and PayPal timing are confirmed.

Missing information:

- Whether PayPal has accepted Vera Rubin as a roadmap option
- Timing and procurement window
- Per-rack/per-SU economics
- Interlock with GCP CUD and current cloud commitments

### Priority 6 - Speech / Voice Commerce

The broader account notes and generated compass mention ASR, speech-to-speech, Parakeet, Riva, VoiceChat, and sub-200ms voice-to-voice targets. The AI Factory deck allocates R&D capacity for "Speech & Speech" and the HTML compass frames speech as a post-GTC collaboration.

Supported requirements:

- Multi-modal ASR + LLM as part of conversational commerce
- Parakeet ASR and Riva as NVIDIA technology candidates
- Voice-to-voice latency target in AI Factory materials
- Tool-calling dependency for voice pipeline noted in account notes

Missing information:

- Whether speech is in production, EA, or POC
- Exact PayPal owner
- LiveKit/Pipecat integration status
- Current WER and E2E voice latency on PayPal data

### Priority 7 - Synthetic Data Generation And Model Improvement Loop

The POR calls out SDG, semantic deduplication, quality filtering, SFT/PEFT, and iterative validation against holdout sets. The HTML compass also positions SDG as part of the quality-gap closure path.

Framework:

1. Identify where GPT-4o succeeds and fails.
2. Select medium- to high-difficulty benchmark questions.
3. Use product-team feedback to validate that benchmark samples represent the workflow.
4. Improve data via SDG, semantic deduplication, and quality filtering.
5. Train through SFT/PEFT/LoRA/DPO as approved.
6. Validate against holdout data.
7. Optimize inference.
8. Package release assets only after benchmark evidence is reconciled.

Missing information:

- Approved synthetic data governance model
- Data privacy review
- Reward model / DPO approval path
- Current training loop owner and cadence

## 04. Team Of Four / Operating Model

No single authoritative Team-of-Four roster was found in the attached files. The following operating model is assembled from the HTML account compass, POR, recap deck, and AI Factory deck. Treat as a working roster until confirmed.

### PayPal Stakeholders

| Name | Role / Signal From Sources | Workstream |
|---|---|---|
| Prakhar Mehrotra | POR sponsor; HTML identifies as SVP, Global Head of AI | AI strategy, NVAIE, model standardization |
| Uma Kona | POR PIC | Agentic AI Commerce POR execution |
| Michelle Gill | POR key stakeholder; HTML ties to agentic commerce messaging | Business stakeholder / SMB and financial services context |
| Mike Edmonds | POR contributor | Contributor, details not specified |
| Srini Venkatesan | PayPal CTO; PayPal Beyond agenda confirms session with NVIDIA Jane Polak Scowcroft | Executive AI / infrastructure narrative |
| Nitin Sharma | HTML identifies as AI Distinguished Engineer and Oslo/RL lead | Oslo / Super Agent / RL integration |
| Farhad Farahani | Recap deck says demo content to be provided by Farhad; public third-party source identifies him with Agentic Commerce | Demo / agentic commerce content; confirm exact role |

### NVIDIA Stakeholders

| Name | Role / Signal From Sources | Workstream |
|---|---|---|
| Dan Holmay | Account owner in HTML and deck author | Account strategy / commercial execution |
| Jessica Clark | Technical lead in HTML and AI Factory materials | Solutions architecture / speech / account technical execution |
| Konstantin Cvetanov | AI Factory proposal team | AI Factory sizing |
| Justin Hodgson | AI Factory technical lead in HTML | AI Factory proposal and technical path |
| Manny Scoullos | AI Factory proposal team | AI Factory |
| Jay Franks | AI Factory software in HTML and recap deck | AI Factory software |
| Pete Arentson | HTML identifies as NALA FSI Sales Leader | FSI segment / NVAIE deal co-owner |
| Bert Condensa / John Sanson / Matt Hull | HTML ties to GTC / EBC AI Factory discussions | AI Factory executive and technical support |

Operating cadence gaps:

- Confirm official Team-of-Four roster.
- Confirm weekly executive and developer cadence.
- Confirm Slack/Teams channel and distribution list.
- Confirm EBC/QBR dates.
- Confirm decision owner for AI Factory purchase.

## 05. Workload Profile Survey - Text Framework

This section converts the workload map and workload-profile survey into a text framework. Tokenomics and volume estimates from the HTML should be treated as draft/account-planning estimates unless confirmed by PayPal telemetry.

| Workload | Current Source-Backed Description | NVIDIA Stack / Candidate Stack | Infra Plan | Gaps |
|---|---|---|---|---|
| Oslo Super Agent | Multi-agent conversational commerce platform integrating recommendation, chat, payments, personalization, ASR + LLM | Nemotron, NIM, NeMo Agent Toolkit, NeMo fine-tuning, Dynamo, Run:ai | Anchor workload for AI Factory | Confirm production status, traffic, SLA, current infra |
| Product Discovery Agent | Pre-purchase exploration, query understanding, catalog search, semantic SKU proposals, ranking, evaluation | Nemotron 8B/Nano, NeMo, LoRA/DPO/SFT, NIM, TensorRT-LLM | NIM microservice deployment candidate | Reconcile benchmark table and model status |
| Payment Foundation Models | Custom PayPal FM around proprietary payments/transaction/merchant data; 300B-token dataset appears in AI Factory math | NeMo Framework, Nemotron, LoRA/DPO, NVFP4, NeMo Curator, SDG | GB300/Vera Rubin training scenarios | Confirm model roadmap and training cadence |
| Commerce Inference | Agentic commerce customer inference, likely merchant/customer specific workloads | NIM, Dynamo, TensorRT-LLM, Run:ai | GB300 and Vera Rubin commerce inference buckets | Confirm customer count and per-customer GPU needs |
| Fraud + Risk ML | Real-time transaction scoring, fraud/risk ML, possible GNN and XGB/Spark acceleration | RAPIDS, cuGraph, cuML, TensorRT | Backfill allocation in AI Factory proposal | Confirm actual models, latency SLA, GPU footprint |
| Recommendation / GNN | Graph-based recommendation / Gen Rec allocation | cuGraph, DGL, RAPIDS, Merlin | GNN / Gen Rec allocation in System 2 | Confirm Merlin replacement path and CUDA 13 issue |
| Speech / ASR | Voice commerce and speech-to-speech front end | Parakeet, Riva, NeMo ASR, TensorRT-LLM | R&D / Speech allocation | Confirm production state, WER, E2E latency |
| Synthetic Data Generation | Data generation for model improvement and benchmark coverage | NeMo Curator, Gretel, SDG, Auto RL | R&D allocation | Confirm privacy, governance, and reward model path |
| Internal Developer AI | NVAIE expansion across developer/data-science workflows | NVAIE, NIM, Nemotron, NeMo Agent Toolkit | NVAIE license expansion; GCP deployable noted in HTML | Confirm license scope and active users |

## 06. AI Factory Recommendation Framework

### GB300 Phase-One Framing

Use GB300 as the immediate proposal path for known workloads where the documents show active sizing: Agentic Commerce, Product Discovery, PayPal FMs, commerce inference, R&D, speech, fraud/risk, and recommendation.

Recommended text:

> The near-term AI Factory recommendation is to validate a GB300 NVL72 phase-one configuration against the active Agentic Commerce workload profile. The sizing should be tied to actual training cadence, current cloud inference costs, model-quality targets, and Oslo/Product Discovery production traffic before any final revenue, spend, or ROI claim is used.

Do not fill:

- Final deal value
- Final rack count
- Final SU count
- ROI
- Time-to-payback

Until the missing inputs are confirmed.

### Vera Rubin Roadmap Framing

Use Vera Rubin as the next-generation scaling view. The attached deck supports a Vera Rubin projection with substantially larger allocations for foundation models, LLM serving, R&D, fraud/risk, commerce inference, and overrun capacity.

Recommended text:

> Vera Rubin NVL72 should be positioned as the follow-on roadmap for PayPal if Agentic Commerce scales from a single platform workload into a multi-merchant, multi-surface commerce AI platform. The workload projection supports the argument that PayPal's long-term need is not only model training or inference, but a full AI Factory spanning foundation models, agent serving, speech, fraud/risk, recommendation, and R&D.

Gaps:

- No source confirms customer acceptance of Vera Rubin roadmap.
- No timing or pricing is confirmed.
- No final interlock with GCP commitments is confirmed.

## 07. Opportunity And NVIDIA Strategy

| Opportunity | Status From Sources | Strategy |
|---|---|---|
| Nemotron / NIM for Product Discovery | Active sprint evidence; model status needs reconciliation | Close quality gap, document benchmark lineage, define migration path from GPT-4o |
| NVAIE expansion | HTML says 683 licenses in procurement | Confirm procurement status and connect to Oslo/Product Discovery production dependencies |
| AI Factory GB300 | Proposal and workload sizing present | Convert workload-profile survey into business case, avoid unsupported ROI |
| Vera Rubin NVL72 | Proposal projection present | Use as roadmap/scale narrative, not near-term committed deal unless PayPal confirms |
| Speech AI | Mentioned across notes and AI Factory plan | Validate owner, technical status, and latency/WER with PayPal data |
| SDG / data curation | POR requirement | Build governance-backed training loop and benchmark expansion plan |
| PR / blueprint | Recap and HTML mention whitepaper/blog/success story | Do not publish benchmark or production claims until reconciled |

## 08. Risks And Competitive Landscape

| Risk | Severity | Source-Backed Rationale | Mitigation |
|---|---|---|---|
| Benchmark inconsistency | High | Recap deck and HTML compass disagree on quality baseline and champion model score | Reconcile challenge set, model version, date, and metric owner |
| Production-status ambiguity | High | HTML says Oslo is in full production; source docs supplied do not include production runbook | Confirm with PayPal technical owner |
| Cloud default path | High | HTML references GCP CUD / H100-B200 range; public and internal sources show active cloud ecosystem | Build cost comparison from confirmed telemetry |
| OpenAI / Google coexistence | High | Public PayPal page references agentic commerce across AI surfaces; HTML frames OpenAI/Google as platform partners | Position NVIDIA as sovereign compute, fine-tuning, AI Factory, and performance layer, not exclusive protocol owner |
| Procurement uncertainty | Medium | NVAIE and AI Factory are described as in procurement/evaluation | Confirm SFDC, Arrow/NECC, and buying process |
| Tool-calling and speech integration | Medium | Account notes cite tool calling as blocker for VoiceChat pipeline | Track to technical dependency owner |
| Unsupported sizing assumptions | Medium | AI Factory proposal uses illustrative workload allocations and assumptions | Label as proposal until PayPal validates workload profile |

## 09. Action Framework

1. Reconcile benchmark lineage.
   Confirm baseline, challenge set, model variant, training method, and current production status. Resolve the 3.18/4.19 and 2.49/3.97 discrepancy before using model claims externally.

2. Confirm Oslo / Product Discovery production state.
   Validate whether Oslo is in full production, pilot, or staged rollout. Confirm current traffic, SLA, cloud/on-prem placement, and model serving stack.

3. Complete workload-profile survey.
   Required fields: current GPUs, current cloud spend, target QPS, training cadence, inference latency SLA, token volume, model sizes, data governance constraints, and customer rollout plan.

4. Convert AI Factory proposal into decision-ready business case.
   Tie GB300 and Vera Rubin options to actual workloads, current cost baseline, projected scale, and PayPal buying timeline.

5. Confirm Team-of-Four operating cadence.
   Lock PayPal sponsor, technical owner, business owner, procurement owner, NVIDIA account owner, NVIDIA technical lead, AI Factory lead, and executive sponsor.

6. Advance NVAIE / NIM commercial path.
   Confirm 683-license procurement status and connect license value to active workloads, not generic developer enablement.

7. Clarify speech roadmap.
   Confirm whether Parakeet/Riva/VoiceChat is a POC, EA, or production requirement; collect WER, latency, and tool-calling needs.

8. Prepare PR / whitepaper only after claim hygiene.
   Use PayPal Beyond and GTC as narrative anchors, but do not publish production, benchmark, or cost claims without reconciled source evidence.

## 10. Information Gaps To Call Out

- Official PayPal-approved Agentic Commerce program name
- Confirmed Oslo production status and production architecture
- Current GPT-4o / Azure / GCP / on-prem model-serving footprint
- Current and target QPS for Product Discovery / Oslo
- Training cadence for 300B-token PayPal dataset
- Approved benchmark set and benchmark owner
- Final champion model name, checkpoint, training recipe, and production date
- Exact NVAIE procurement status
- Current GCP CUD status and remaining commitment
- Final GB300 / Vera Rubin buying window
- Per-rack / per-SU economics
- Confirmed Team-of-Four roster
- Confirmed EBC/QBR and weekly operating cadence
- PayPal-approved PR, whitepaper, and technology-blog timeline

## 11. Suggested Narrative Spine

1. PayPal is not just adding AI checkout; it is building an agentic commerce platform for merchants.
2. The first technical priority is making Product Discovery cheaper, faster, and accurate enough to replace or reduce GPT-4o dependence.
3. The second priority is scaling from a model sprint into a repeatable production AI platform: NIM, NVAIE, NeMo, Run:ai, Dynamo, and AI Factory.
4. The third priority is broadening the workload from Product Discovery into speech, recommendation, fraud/risk, payment foundation models, and merchant-facing inference.
5. GB300 is the immediate AI Factory sizing path; Vera Rubin is the next-generation scale roadmap.
6. The account should not advance unsupported revenue, ROI, benchmark, or production claims until source gaps are closed.

## 12. Source Links Used For Public Validation

- PayPal agentic commerce page: https://www.paypal.com/us/business/ai
- PayPal strategic reorganization announcement, Apr. 29, 2026: https://newsroom.paypal-corp.com/2026-04-29-PayPal-Announces-Strategic-Reorganization-to-Accelerate-Growth
- PayPal Beyond 2026 agenda: https://paypalevents.swoogo.com/beyond26/session-catalog
