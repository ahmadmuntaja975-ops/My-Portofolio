# Ahmad Muntaja Zubair

**BS Artificial Intelligence · UMT Lahore**  
[Portfolio](https://ahmadmuntaja975-ops.github.io/My-Portofolio/) · [LinkedIn](https://www.linkedin.com/in/ahmad-muntaja-zubair-ba9175390) · [GitHub](https://github.com/ahmadmuntaja975-ops)

I build tools that let people check an AI system’s answers. My work connects document search, model evaluation and browser interfaces, mostly in Python and JavaScript.

## What changes when you split a document differently?

In [DocuMind AI](https://github.com/ahmadmuntaja975-ops/DocuMind-Ai), I compared two ways of splitting 112 pages of NIST guidance. I ran the same 50 questions against both indexes, including 10 questions the documents couldn’t answer.

| Method | Retrieval F1 | Citation precision | Mean response time |
| :--- | ---: | ---: | ---: |
| Fixed word windows | 42.83% | 41.67% | **31.51 s** |
| Recursive character splitting | **44.33%** | **53.12%** | 48.99 s |

Recursive splitting improved citation precision by **11.45 percentage points**. Answers took **17.48 seconds longer** on average. The configurations also differed in chunk size and overlap, so the comparison reflects all three choices.

[Try document search](https://ahmadmuntaja975-ops.github.io/DocuMind-Ai/) · [Inspect the evaluation](https://ahmadmuntaja975-ops.github.io/DocuMind-Ai/evaluation.html)

## Selected projects

| Project | What to try |
| :--- | :--- |
| [RAG Insight](https://github.com/ahmadmuntaja975-ops/RAG-Insight) | [Compare reports](https://ahmadmuntaja975-ops.github.io/RAG-Insight/) to see when a system finds the right passage but cites the wrong page. |
| [TokenLab V2](https://github.com/ahmadmuntaja975-ops/TokenLab-V2) | [Explore the dashboard](https://ahmadmuntaja975-ops.github.io/TokenLab-V2/) or run a local experiment to measure how caching and routing affect token use. |
| [DeepTrace AI](https://github.com/ahmadmuntaja975-ops/DeepTrace-AI-v2) | [Inspect a frame](https://ahmadmuntaja975-ops.github.io/DeepTrace-AI-v2/) with landmark and texture overlays. The scores are experimental. |
| [Atlas 50](https://github.com/ahmadmuntaja975-ops/Atlas-50) | [Run an algorithm](https://ahmadmuntaja975-ops.github.io/Atlas-50/), change the input and compare the plots. |
| [SectionWeaver](https://github.com/ahmadmuntaja975-ops/SectionWeaver) | Find clash-free university timetables and rank them by time between classes. |

## Project directory

[Web & AI](#web--ai) · [Student tools](#student-tools) · [Machine learning](#machine-learning) · [Data analysis](#data-analysis) · [Developer tools](#developer-tools) · [Math & systems](#math--systems)

Open [index.html](./index.html) locally to browse the collection. The Python tools include example inputs, outputs and a reference test. Each source link opens a repository or a dedicated project branch.

## Web & AI

- [Campus Analytic Engine](https://github.com/ahmadmuntaja975-ops/University-Campus-Analytic-Engine) — Manage courses, attendance, grades and fees in a C++ university records system.
- [Portfolio](https://github.com/ahmadmuntaja975-ops/My-Portofolio) — Explore my AI and software projects, search the collection and inspect sample runs for the Python tools.
- [SkyCast](https://github.com/ahmadmuntaja975-ops/Advance-Weather-App) — Look up a city’s current weather, compare hourly conditions and plan around a five-day forecast. [Site](https://ahmadmuntaja975-ops.github.io/Advance-Weather-App/)
- [Nexus AI](https://github.com/ahmadmuntaja975-ops/Nexus-Ai) — Organize notes, private documents and AI conversations in a personal workspace with Supabase authentication. [Site](https://ahmadmuntaja975-ops.github.io/Nexus-Ai/)
- [DocuMind AI](https://github.com/ahmadmuntaja975-ops/DocuMind-Ai) — Ask questions about documents and trace answers to the source passages and page numbers. Compare two ways of splitting the text. [Site](https://ahmadmuntaja975-ops.github.io/DocuMind-Ai/)
- [RAG Insight](https://github.com/ahmadmuntaja975-ops/RAG-Insight) — Run a 50-question benchmark to see how retrieval, answer keywords and citations perform across a document collection. [Site](https://ahmadmuntaja975-ops.github.io/RAG-Insight/)
- [DeepTrace AI v2](https://github.com/ahmadmuntaja975-ops/DeepTrace-AI-v2) — Inspect images and sampled video frames with face landmarks, frequency analysis and synthetic media scores. Scores are experimental signals, not proof of manipulation. [Site](https://ahmadmuntaja975-ops.github.io/DeepTrace-AI-v2/)
- [TokenLab v2](https://github.com/ahmadmuntaja975-ops/TokenLab-V2) — Explore token usage in a historical dashboard and run a separate reproducible Ollama benchmark on synthetic inputs. [Site](https://ahmadmuntaja975-ops.github.io/TokenLab-V2/)
- [DeepTrace AI](https://github.com/ahmadmuntaja975-ops/DeepTrace-AI) — Upload an image or video to inspect sampled frames and model predictions in a browser-based media forensics prototype. [Site](https://ahmadmuntaja975-ops.github.io/DeepTrace-AI/)
- [Raabta](https://github.com/ahmadmuntaja975-ops/Raabta) — Route Roman Urdu support messages by confidence. On 84 held-out texts, 38 were routed automatically, 33 of those correctly. The other 46 went to human review. [Site](https://ahmadmuntaja975-ops.github.io/Raabta/)
- [Resume Matcher AI](https://github.com/ahmadmuntaja975-ops/resume-matcher-ai) — Generate fictional candidate and job records, verify checksums and run Python tests for a reproducible resume-matching dataset.
- [Atlas 50](https://github.com/ahmadmuntaja975-ops/Atlas-50) — Experiment with 50 algorithms in a browser, from clustering to CPU scheduling. Edit the inputs, inspect the plots and export JSON. [Site](https://ahmadmuntaja975-ops.github.io/Atlas-50/)

## Student tools

- [GradeCompass](https://github.com/ahmadmuntaja975-ops/GradeCompass) — Plan the average mark needed on remaining coursework to reach a target grade.
- [SectionWeaver](https://github.com/ahmadmuntaja975-ops/SectionWeaver) — Enumerate clash-free university timetables and rank them by idle time.
- [RecallPilot](https://github.com/ahmadmuntaja975-ops/RecallPilot) — Build an adaptive flashcard review calendar from recall scores.
- [AttendanceBuffer](https://github.com/ahmadmuntaja975-ops/AttendanceBuffer) — Calculate attendance headroom and recovery scenarios for each course.
- [ExamSprint](https://github.com/ahmadmuntaja975-ops/ExamSprint) — Distribute integer study sessions by topic priority using largest remainders.
- [RubricSignal](https://github.com/ahmadmuntaja975-ops/RubricSignal) — Measure agreement between two graders with Cohen’s kappa and a disagreement log.
- [PeerCircle](https://github.com/ahmadmuntaja975-ops/PeerCircle) — Generate round-robin peer review pairs with byes for odd class sizes.
- [TranscriptPulse](https://github.com/ahmadmuntaja975-ops/TranscriptPulse) — Compute credit-weighted semester and cumulative GPAs after course retakes.
- [FocusLedger](https://github.com/ahmadmuntaja975-ops/FocusLedger) — Merge overlapping study intervals and identify the longest uninterrupted break.
- [QuestionForge](https://github.com/ahmadmuntaja975-ops/QuestionForge) — Assemble a reproducible quiz with difficulty quotas and a separate answer key.

## Machine learning

- [CalibrationAtlas](https://github.com/ahmadmuntaja975-ops/CalibrationAtlas) — Measure classifier calibration by confidence bin.
- [DriftGauge](https://github.com/ahmadmuntaja975-ops/DriftGauge) — Detect categorical dataset drift with Jensen-Shannon divergence.
- [LabelMatrix](https://github.com/ahmadmuntaja975-ops/LabelMatrix) — Evaluate multi-class predictions with per-class F1 scores.
- [SplitGuard](https://github.com/ahmadmuntaja975-ops/SplitGuard) — Find group leakage across training and test partitions.
- [ThresholdCraft](https://github.com/ahmadmuntaja975-ops/ThresholdCraft) — Select a binary classification threshold using asymmetric error costs.
- [VectorBlend](https://github.com/ahmadmuntaja975-ops/VectorBlend) — Fuse ranked search results with reciprocal rank fusion.
- [PromptBudget](https://github.com/ahmadmuntaja975-ops/PromptBudget) — Plan context packing for a language model with a reserved generation allowance.
- [BeamNotebook](https://github.com/ahmadmuntaja975-ops/BeamNotebook) — Trace beam search through a token transition graph.
- [StrataFold](https://github.com/ahmadmuntaja975-ops/StrataFold) — Generate reproducible stratified cross-validation indices.
- [PerceptronPad](https://github.com/ahmadmuntaja975-ops/PerceptronPad) — Train a linear perceptron and inspect convergence by epoch.

## Data analysis

- [SchemaPulse](https://github.com/ahmadmuntaja975-ops/SchemaPulse) — Infer a tabular schema and flag mixed types or missing fields.
- [JsonTrail](https://github.com/ahmadmuntaja975-ops/JsonTrail) — Produce a recursive change log between two JSON documents.
- [PivotMint](https://github.com/ahmadmuntaja975-ops/PivotMint) — Aggregate records into a two-dimensional pivot table with row totals.
- [GapMender](https://github.com/ahmadmuntaja975-ops/GapMender) — Interpolate missing time series readings while retaining an imputation log.
- [CohortGrid](https://github.com/ahmadmuntaja975-ops/CohortGrid) — Compute user retention relative to each user’s first active period.
- [FunnelTrace](https://github.com/ahmadmuntaja975-ops/FunnelTrace) — Measure ordered event conversion and identify the largest drop-off.
- [StreamReservoir](https://github.com/ahmadmuntaja975-ops/StreamReservoir) — Sample a fixed number of records without replacement from an iterator.
- [RankBridge](https://github.com/ahmadmuntaja975-ops/RankBridge) — Calculate Spearman correlation with average ranks for ties.
- [BalanceBench](https://github.com/ahmadmuntaja975-ops/BalanceBench) — Rebalance labeled records through reproducible minority oversampling.
- [EventStitch](https://github.com/ahmadmuntaja975-ops/EventStitch) — Reconstruct user sessions from timestamped events with an inactivity cutoff.

## Developer tools

- [ImportScope](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/ImportScope) — Extract Python imports and aliases without executing the source.
- [ComplexityScout](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/ComplexityScout) — Highlight branching hotspots in Python functions using static syntax trees.
- [ReleaseScribe](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/ReleaseScribe) — Turn conventional commit messages into grouped release notes with a proposed version.
- [MarkdownCompass](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/MarkdownCompass) — Build nested Markdown outlines and detect skipped heading levels.
- [TestFlare](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/TestFlare) — Rank flaky test histories by how often outcomes change.
- [LatencyLedger](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/LatencyLedger) — Summarize endpoint performance and error rates from request traces.
- [RetryCanvas](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/RetryCanvas) — Simulate exponential backoff with capped full jitter and a time budget.
- [ConfigCascade](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/ConfigCascade) — Merge layered application settings and track overwritten values.
- [ContractDelta](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/ContractDelta) — Compare API field contracts and flag potentially breaking changes.
- [PatchMeter](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/PatchMeter) — Measure additions and deletions by file in unified text diffs.

## Math & systems

- [RowReduceLab](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/RowReduceLab) — Solve linear systems with exact rational row reduction and classify the solution set.
- [MarkovWalk](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/MarkovWalk) — Project a probability distribution through a finite Markov chain.
- [DiceFoundry](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/DiceFoundry) — Compute exact sums and tail probabilities for mixed dice using convolution.
- [BayesStream](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/BayesStream) — Update discrete hypothesis probabilities as evidence arrives.
- [BitShiftStudio](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/BitShiftStudio) — Trace logical and arithmetic shifts in fixed-width two’s complement registers.
- [MipsFieldKit](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/MipsFieldKit) — Decode MIPS32 instruction fields and resolve PC-relative branch destinations.
- [PageLens](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/PageLens) — Translate virtual addresses with a page table and identify unmapped pages.
- [EndianBench](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/EndianBench) — Read integer fields from a hex byte stream under two byte orders.
- [LogicGrid](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/LogicGrid) — Evaluate combinational gate networks and generate complete truth tables.
- [FloatInspector](https://github.com/ahmadmuntaja975-ops/My-Portofolio/tree/project/FloatInspector) — Inspect IEEE 754 binary32 fields and quantify rounding error.
