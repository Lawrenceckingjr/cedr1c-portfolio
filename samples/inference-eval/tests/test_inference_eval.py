# Copyright (c) 2026 CEDR1C. All rights reserved. Evaluation use only; see LICENSE in the repository root.
"""Tests for inference_eval. Standard library only: run with `python3 -m unittest discover -s tests -v`."""
import contextlib
import io
import json
import os
import socket
import tempfile
import time
import unittest
import urllib.error
import urllib.request

from inference_eval import dataset, evaluate, metrics, models
from inference_eval import server as server_module
from inference_eval.server import MAX_BODY, ModelServer


def post(url: str, body: bytes, content_type: str = "application/json"):
    req = urllib.request.Request(url, data=body, headers={"Content-Type": content_type})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def quiet_main(argv):
    """Run the evaluator CLI and return its exit code without printing the report into the test output."""
    with contextlib.redirect_stdout(io.StringIO()):
        return evaluate.main(argv)


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class MetricsTests(unittest.TestCase):
    def test_accuracy_known_value(self):
        self.assertEqual(metrics.accuracy(["a", "b"], ["a", "a"]), 0.5)

    def test_accuracy_rejects_mismatched_and_empty_input(self):
        with self.assertRaises(ValueError):
            metrics.accuracy(["a"], ["a", "b"])
        with self.assertRaises(ValueError):
            metrics.accuracy([], [])

    def test_macro_f1_known_value(self):
        # class a: tp=1 fp=0 fn=1 -> 2/3 ; class b: tp=2 fp=1 fn=0 -> 4/5 ; macro = (2/3 + 4/5) / 2
        got = metrics.macro_f1(["a", "a", "b", "b"], ["a", "b", "b", "b"], ["a", "b"])
        self.assertAlmostEqual(got, (2 / 3 + 4 / 5) / 2, places=9)

    def test_confusion_matrix_counts(self):
        cm = metrics.confusion(["a", "a", "b"], ["a", "b", "b"], ["a", "b"])
        self.assertEqual(cm, {"a": {"a": 1, "b": 1}, "b": {"a": 0, "b": 1}})

    def test_misaligned_inputs_raise_instead_of_silently_truncating(self):
        """Regression: zip() without strict=True used to drop the extra items and return a plausible but wrong number."""
        for fn in (lambda: metrics.macro_f1(["a"], ["a", "b"], ["a", "b"]), lambda: metrics.confusion(["a", "b"], ["a"], ["a", "b"]),
                   lambda: metrics.f1_per_class(["a"], ["a", "a"], ["a"])):
            with self.assertRaises(ValueError):
                fn()

    def test_percentile_nearest_rank(self):
        values = list(range(1, 101))
        self.assertEqual([metrics.percentile(values, q) for q in (50, 95, 99, 100)], [50, 95, 99, 100])
        self.assertEqual(metrics.percentile([5.0], 99), 5.0)

    def test_percentile_rounds_the_rank_up_not_down(self):
        """Regression: a suite that only used 1..100 could not tell ceil from int(); non-integer ranks must round UP."""
        self.assertEqual(metrics.percentile([10, 20, 30, 40, 50], 90), 50)    # rank 4.5 -> 5
        self.assertEqual(metrics.percentile([1, 2, 3, 4], 60), 3)              # rank 2.4 -> 3
        self.assertEqual(metrics.percentile([1, 2, 3, 4], 1), 1)               # rank 0.04 -> 1

    def test_percentile_rejects_empty_and_bad_q(self):
        with self.assertRaises(ValueError):
            metrics.percentile([], 50)
        with self.assertRaises(ValueError):
            metrics.percentile([1, 2], 101)


class DatasetAndModelTests(unittest.TestCase):
    def test_dataset_is_deterministic_and_seed_sensitive(self):
        self.assertEqual(dataset.generate(50, seed=3), dataset.generate(50, seed=3))
        self.assertNotEqual(dataset.generate(50, seed=3), dataset.generate(50, seed=4))

    def test_dataset_labels_are_valid_and_n_is_validated(self):
        for item in dataset.generate(100):
            self.assertIn(item.category, dataset.CATEGORIES)
            self.assertIn(item.urgency, dataset.URGENCIES)
        with self.assertRaises(ValueError):
            dataset.generate(0)

    def test_keyword_model_known_examples(self):
        self.assertEqual(models.keyword("I was charged twice for my invoice urgent")[:2], ("billing", "high"))
        self.assertEqual(models.keyword("The page freezes after login no rush")[:2], ("bug", "low"))
        self.assertEqual(models.keyword("Just saying hello to the team")[:2], ("other", "normal"))


class ServerContractTests(unittest.TestCase):
    srv: ModelServer

    @classmethod
    def setUpClass(cls):
        cls.srv = ModelServer(model="keyword").start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()

    def test_health(self):
        with urllib.request.urlopen(self.srv.url + "/health", timeout=5) as r:
            self.assertEqual(json.loads(r.read()), {"status": "ok", "model": "keyword"})

    def test_classify_ok(self):
        status, body = post(self.srv.url + "/v1/classify", json.dumps({"text": "Please send a refund"}).encode())
        self.assertEqual(status, 200)
        self.assertEqual((body["category"], body["model"]), ("billing", "keyword"))

    def test_invalid_inputs_are_rejected_with_400(self):
        for raw in (b"not json", b"[]", b'{"text": 5}', b'{"text": "   "}', b"{}"):
            status, body = post(self.srv.url + "/v1/classify", raw)
            self.assertEqual(status, 400, raw)
            self.assertIn("error", body)

    def test_oversize_body_is_rejected_with_413(self):
        status, _ = post(self.srv.url + "/v1/classify", json.dumps({"text": "x" * (MAX_BODY + 1)}).encode())
        self.assertEqual(status, 413)

    def test_unknown_path_is_404(self):
        status, _ = post(self.srv.url + "/nope", b"{}")
        self.assertEqual(status, 404)

    def test_busy_port_gives_a_clear_message_not_a_traceback(self):
        """Regression: starting the server on a port that is already taken used to end in a raw OSError traceback."""
        with socket.socket() as taken:
            taken.bind(("127.0.0.1", 0))
            taken.listen(1)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                code = server_module.main(["--port", str(taken.getsockname()[1])])
        self.assertEqual(code, 2)
        self.assertIn("already in use", err.getvalue())
        self.assertNotIn("Traceback", err.getvalue())

    def test_unknown_model_name_is_rejected_at_startup(self):
        with self.assertRaises(ValueError):
            ModelServer(model="does-not-exist")


class EvaluationTests(unittest.TestCase):
    def test_good_model_meets_the_bar(self):
        srv = ModelServer(model="keyword").start()
        try:
            report = evaluate.run(srv.url, n=120, concurrency=4)
        finally:
            srv.stop()
        self.assertTrue(report["passed"], report)
        self.assertEqual((report["requested"], report["succeeded"], report["failed"]), (120, 120, 0))
        self.assertGreaterEqual(report["category_accuracy"], 0.95)
        self.assertLessEqual(report["latency_ms"]["p50"], report["latency_ms"]["p99"])

    def test_negative_control_broken_model_is_reported_as_failure(self):
        """If this test ever passes the evaluator for the broken model, the evaluator cannot be trusted."""
        srv = ModelServer(model="always-urgent").start()
        try:
            report = evaluate.run(srv.url, n=120, concurrency=4)
            code = quiet_main(["--url", srv.url, "--n", "40"])
        finally:
            srv.stop()
        self.assertFalse(report["passed"])
        self.assertLess(report["category_accuracy"], 0.5)
        self.assertEqual(code, 1)

    def test_flaky_server_failures_are_counted_not_hidden(self):
        srv = ModelServer(model="keyword", fail_every=4).start()
        try:
            report = evaluate.run(srv.url, n=40, concurrency=1)
        finally:
            srv.stop()
        self.assertEqual(report["failed"], 10)
        self.assertEqual(report["errors"], {"HTTPError": 10})
        self.assertFalse(report["passed"])

    def test_nothing_listening_exits_with_2(self):
        self.assertEqual(quiet_main(["--url", f"http://127.0.0.1:{free_port()}", "--n", "5", "--timeout", "1"]), 2)

    def test_slow_server_times_out(self):
        srv = ModelServer(model="keyword", latency_ms=400).start()
        try:
            report = evaluate.run(srv.url, n=4, concurrency=2, timeout=0.05)
        finally:
            srv.stop()
        self.assertEqual(report["failed"], 4)
        self.assertFalse(report["passed"])

    def test_client_disconnect_is_routine_and_leaves_no_traceback(self):
        """Regression: a client that times out and leaves must not make the server dump a BrokenPipeError traceback."""
        srv = ModelServer(model="keyword", latency_ms=300).start()
        err = io.StringIO()
        try:
            with contextlib.redirect_stderr(err):
                evaluate.run(srv.url, n=3, concurrency=3, timeout=0.05)
                time.sleep(0.7)          # let the server finish its delayed (and now unwanted) replies
            status, _ = post(srv.url + "/v1/classify", json.dumps({"text": "Please send a refund"}).encode())
        finally:
            srv.stop()
        self.assertNotIn("Traceback", err.getvalue())
        self.assertEqual(status, 200)    # and the server is still healthy afterwards

    def test_cli_writes_report_file(self):
        srv = ModelServer(model="keyword").start()
        try:
            with tempfile.TemporaryDirectory() as d:
                out = os.path.join(d, "report.json")
                code = quiet_main(["--url", srv.url, "--n", "30", "--out", out])
                with open(out) as fh:
                    saved = json.load(fh)
        finally:
            srv.stop()
        self.assertEqual(code, 0)
        self.assertEqual(saved["requested"], 30)


if __name__ == "__main__":
    unittest.main()
