import unittest
from src.main import MistralAIWorkloadMonitor

class TestMistralAIWorkloadMonitor(unittest.TestCase):
    def test_audit_fail(self):
        monitor = MistralAIWorkloadMonitor()
        res = monitor.audit_workload({"gpu_utilization_pct": 5, "pod_oom_count": 1})
        self.assertEqual(res["status"], "UNSTABLE")
        self.assertEqual(len(res["findings"]), 2)

    def test_audit_pass(self):
        monitor = MistralAIWorkloadMonitor()
        res = monitor.audit_workload({"gpu_utilization_pct": 85, "pod_oom_count": 0})
        self.assertEqual(res["status"], "HEALTHY")
