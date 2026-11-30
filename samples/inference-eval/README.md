# inference-eval

**A demonstration of the serving and evaluation approach.** A compact classifier server and an evaluator for it, using only the Python standard library. The "models" are deterministic rule-based mocks and every input is synthetic.

## Why it exists
To show, in a few hundred lines, the pieces around a model that tend to be skipped: a clear serving contract with input validation, an evaluator with proper metrics and latency percentiles, an exit code that CI can act on, and tests that prove the evaluator reports a **bad** model as a failure.

## Run it (Python 3.10+, tested on 3.12; nothing to install)
```bash
cd samples/inference-eval
python3 -m unittest discover -s tests -v          # the test suite

python3 -m inference_eval.server --port 18088 & SERVER=$!    # a good mock model
sleep 1
python3 -m inference_eval.evaluate --url http://127.0.0.1:18088 --n 200   # exit code 0
kill $SERVER

python3 -m inference_eval.server --port 18089 --model always-urgent & SERVER=$!    # a deliberately broken mock model
sleep 1
python3 -m inference_eval.evaluate --url http://127.0.0.1:18089 --n 200   # exit code 1
kill $SERVER   # (the evaluator exited 1 on purpose: it reports the broken model as a failure)
```

## The contract
`POST /v1/classify` with `{"text": "..."}` returns `{"category", "urgency", "confidence", "model"}`. `GET /health` returns status. Invalid JSON or a missing or non-string `text` gives 400, a body over 8 KiB gives 413, an unknown path 404. The server binds to `127.0.0.1` only. Options simulate fixed latency and a failure on every Nth request.

## The evaluator
Runs a deterministic synthetic dataset (same seed, same items) through any server that speaks the contract, with a thread pool and a per-request timeout. It reports category and urgency accuracy, macro-F1, an urgency confusion matrix, latency p50/p95/p99, throughput, and every failed request by error type. Exit code: 0 quality bar met, 1 not met, 2 could not evaluate.

## What the tests prove
Known-value maths for accuracy, F1 and nearest-rank percentiles; misaligned inputs raise instead of silently truncating (a defect I found and fixed); the dataset is deterministic; the server rejects bad input correctly and survives a client that disconnects; the evaluator passes the good model, **fails the broken model** (the negative control), counts a flaky server's failures instead of hiding them, and exits 2 when nothing responds.

## Limits
Mock rule-based models, not machine learning. Synthetic data. No authentication or TLS (it is a local demonstration). Throughput numbers from this sample depend on your machine and mean little.
