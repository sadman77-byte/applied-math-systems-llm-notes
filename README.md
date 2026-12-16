# Applied-math-systems-llm-notes

---
**Applied Math & Core Mechanics: Systems, Uncertainty, and LLMs**

A structured reference repository documenting 19 foundational mathematical and mechanistic concepts across distributed systems performance, probabilistic/statistical/causal reasoning, and Large Language Model (LLM) internals—built from an applied math and first-principles perspective without relying on coding.

### 1. Systems, Performance & Resilience (8 Topics)

* **Throughput:** Rate of successful requests or units processed per unit of time ($\text{Throughput} = \frac{\text{Completed Work}}{\text{Time}}$). Tracks system capacity under load.
* **Mean Latency (গড় Latency):** Average response or processing time across requests ($\frac{1}{n}\sum_{i=1}^{n} t_i$). Useful as a baseline, though easily skewed by extreme outliers.
* **Percentile Latency:** Response time threshold below which a given percentage of requests fall (e.g., p95, p99). Exposes tail-latency bottlenecks hidden by averages.
* **Error Rate:** Proportion of failed or invalid requests relative to total requests ($\frac{\text{Failed Requests}}{\text{Total Requests}}$). Monitors reliability and degradation.
* **Availability:** Fraction of time a system remains operational and able to serve requests ($\text{Availability} = \frac{\text{Uptime}}{\text{Uptime} + \text{Downtime}}$, often expressed in "nines" such as 99.9%).
* **Rate Limiting:** Controlling incoming request volume over a time window (such as token bucket or leaky bucket math) to protect downstream resources from overload.
* **Retry Backoff:** Spacing out retry attempts after transient failures—typically using exponential growth plus jitter—to avoid retry storms and synchronized congestion.
* **Little's Law:** Fundamental queueing relationship connecting average concurrency ($L$), arrival/throughput rate ($\lambda$), and average time in system ($W$): $L = \lambda \times W$.

### 2. Probability, Uncertainty, Statistics & Causality (5 Topics)

* **Bayes' Theorem:** Updating prior beliefs ($P(H)$) into posterior probabilities ($P(H \mid E)$) given observed evidence ($E$): $P(H \mid E) = \frac{P(E \mid H)P(H)}{P(E)}$.
* **Wilson Score Interval:** A binomial confidence interval method that estimates a reliable lower and upper bound for a true positive proportion ($\hat{p}$ over $n$ trials)—avoiding the flaws of normal approximation when sample size $n$ is small or success rate is near 0% or 100%.
* **Gaussian Process (GP):** A non-parametric distribution over functions defined by a mean function and a covariance (kernel) function $k(x, x')$, providing both predictions and explicit uncertainty bounds.
* **Causal Inference:** Distinguishing cause-and-effect relationships from mere statistical correlation—evaluating interventions and counterfactuals rather than observational associations alone.
* **Matrix & Vector:** Representing quantities, features, transformations, and relationships as ordered arrays—vectors ($v \in \mathbb{R}^d$) and matrices ($A \in \mathbb{R}^{m \times n}$)—and using dot products, norms, and matrix multiplication to model linear mappings and projections.

### 3. AI / LLM Core & Applications (6 Topics)

* **Retrieval-Augmented Generation (RAG):** Grounding model responses by retrieving relevant external passages (often scored via vector similarity such as cosine similarity) and conditioning generation on that context.
* **Multi-Head Attention:** Running scaled dot-product attention across multiple parallel representation subspaces so the model can attend to different positional and semantic relationships simultaneously: $\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$.
* **Softmax & Loss:** Converting raw logits $z_i$ into a normalized probability distribution via softmax ($\frac{e^{z_i}}{\sum_j e^{z_j}}$) and measuring prediction error (such as cross-entropy loss) to guide parameter updates.
* **Forward Pass, Backpropagation & Gradient Descent:** Propagating inputs through weighted layers with non-linear activations ($\sigma(z) = \frac{1}{1 + e^{-z}}$), computing Binary Cross-Entropy loss, and propagating error gradients backward via the chain rule ($\delta^{(l)} = (W^{(l+1)})^\top \delta^{(l+1)} \odot \sigma'(Z^{(l)})$) to iteratively update weights ($W \leftarrow W - \eta \frac{\partial L}{\partial W}$).
* **Embeddings:** Mapping discrete tokens, text, or items into dense continuous vector spaces where geometric distance and direction encode semantic or structural relationships.
* **Attention Number Change:** Analyzing how changing the number of attention heads ($h$) or query/key/value head groupings alters per-head dimension ($d_k = d_{\text{model}}/h$), representational diversity, memory footprint, and compute trade-offs.

### Summary Matrix

| Domain | Count | Core Focus |
| --- | --- | --- |
| **Systems, Performance & Resilience** | 8 | Flow, queues, tail behavior, fault tolerance |
| **Probability, Uncertainty, Statistics & Causality** | 5 | Belief updates, interval bounds, functional uncertainty, cause vs. correlation, linear algebra structures |
| **AI / LLM Core & Applications** | 6 | Retrieval, attention mechanics, probability/loss, neural optimization (forward/backprop), vector geometry |
