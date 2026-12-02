import json
import time
import urllib.request

results = []
for length in (50, 200, 500):
    prompt = "Provide a concise explanation of customer churn factors. " + "context " * length + "Answer in two sentences."
    payload = json.dumps({"model": "mistral:7b-instruct-q4_K_M", "prompt": prompt, "stream": True, "options": {"temperature": 0, "num_predict": 12}}).encode()
    request = urllib.request.Request("http://127.0.0.1:11434/api/generate", data=payload, headers={"Content-Type": "application/json"})
    started = time.perf_counter()
    first = None
    final = {}
    with urllib.request.urlopen(request, timeout=600) as response:
        for raw in response:
            event = json.loads(raw)
            if first is None and event.get("response"):
                first = time.perf_counter()
            if event.get("done"):
                final = event
    ttft_ms = round(((first or time.perf_counter()) - started) * 1000, 2)
    tps = round(final.get("eval_count", 0) / (final.get("eval_duration", 1) / 1e9), 3) if final.get("eval_duration") else None
    row = {"prompt_length_approx_tokens": length, "ttft_ms": ttft_ms, "tps": tps, "eval_count": final.get("eval_count"), "prompt_eval_count": final.get("prompt_eval_count"), "total_duration_ns": final.get("total_duration")}
    results.append(row)
    print(json.dumps(row), flush=True)
with open("task1-benchmark.json", "w") as handle:
    json.dump(results, handle, indent=2)
    handle.write("\n")
