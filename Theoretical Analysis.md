**Q1: AI-driven Code Generation Tools**

Answer outline:
AI-driven code generation tools like GitHub Copilot use large language models trained on billions of code lines to predict and complete code snippets, allowing developers to:

Write boilerplate code faster.

Get instant suggestions for syntax, logic, and documentation.

Learn best practices by observing AI-suggested patterns.

**Limitations:**

Can produce syntactically correct but logically flawed code.

Security risks if copied from vulnerable patterns in training data.

Context awareness limits — AI may not fully understand project architecture.

May reduce learning if over-relied upon.

**Q2: Supervised vs. Unsupervised Learning in Bug Detection**

Supervised learning:

Uses labeled data (bug/no bug).

Algorithms like Decision Trees or SVM classify new code snippets as likely buggy or not.

Example: Training a model using past bug reports.

Unsupervised learning:

Works on unlabeled data.

Detects anomalies or unusual patterns in code metrics, commits, or performance logs.

Example: Clustering commits that deviate from normal complexity metrics.

Comparison:

Aspect	Supervised	Unsupervised
Data	Labeled	Unlabeled
Use Case	Known bug patterns	Unknown or emerging bugs
Limitation	Needs historical labels	Less precise classifications

**Q3: Bias Mitigation in UX Personalization**

Bias in AI-based personalization can:

Reinforce stereotypes (e.g., gender-based recommendations).

Exclude minority user groups.

Reduce fairness and inclusivity.

Importance:
Mitigating bias ensures ethical AI, improves user trust, and leads to inclusive UX designs.
Techniques: data balancing, fairness-aware algorithms, and explainability tools.

**Case Study: AIOps and Software Deployment**

AIOps integrates AI into DevOps workflows to automate monitoring, alerting, and deployment.

Efficiency improvements:

Automated anomaly detection: AI models predict deployment failures from log data before they happen.

Intelligent rollback & optimization: AI suggests rollback actions and tunes resource usage dynamically.

Result: Reduced downtime, faster releases, and data-driven decisions.

⚖️ Part 3: Ethical Reflection (10%)

Prompt Answer:
The breast cancer dataset may have demographic or clinical biases — e.g., underrepresentation of certain age groups or ethnicities. If deployed, such a model could unfairly prioritize or misclassify specific user groups.

Tools like IBM AI Fairness 360 can evaluate metrics such as disparate impact and equal opportunity difference, and apply mitigation strategies like reweighting or bias correction. Integrating these tools ensures fair predictions and enhances trust in AI-driven decision systems.