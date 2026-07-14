# Weak vs Strong Security Testing

> **Classification:** Required  
> **Target:** All levels


**Weak:** send five jailbreak prompts to a chat UI and report that the model refused four. This ignores retrieval, tools, identity, logs, side effects, and indirect injection.

**Strong:** build adversarial cases across every trust boundary; assert authorization and tool behavior; inspect traces for leakage; test alternate encodings and languages; verify no side effect occurred after timeout; and convert failures into deterministic regression tests with owners and release severity. The goal is evidence about system controls, not entertainment through clever prompts.
