from pathlib import Path

from google_fde_lab.evaluation import evaluate_suite
from google_fde_lab.factory import build_service
from google_fde_lab.fixtures import load_eval_cases
from google_fde_lab.release_gate import ReleaseGate

root = Path(__file__).resolve().parents[1]
service = build_service(root / "data/knowledge_base")
cases = load_eval_cases(root / "data/evals/golden_cases.jsonl")
results = evaluate_suite(service, cases)
for result in results:
    status = "PASS" if result.passed else "FAIL"
    print(f"{result.case_id}: {status} recall={result.expected_term_recall:.2f} {result.details}")
decision = ReleaseGate(0.90).decide(results)
gate_status = "PASS" if decision.passed else "FAIL"
print(
    f"gate={gate_status} pass_rate={decision.pass_rate:.2f} "
    f"automatic_failures={decision.automatic_failures}"
)
raise SystemExit(0 if decision.passed else 1)
