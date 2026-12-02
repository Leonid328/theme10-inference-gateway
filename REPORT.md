# Theme 10 - Inference Infrastructure

## Task 1 - Ollama CPU benchmark

| Prompt length | TTFT (ms) | TPS |
|--|--:|--:|
| ~50 tokens | 18,325 | 0.434 |
| ~200 tokens | 6,493 | 0.442 |
| ~500 tokens | 11,906 | 0.438 |

Longer prompts require more prefill computation, so they can increase time to first token. Decode speed was stable at about 0.44 tokens/s because decoding generates tokens sequentially.

## Task 2 - LiteLLM fallback

The chat route uses local Ollama first. If it is unavailable, LiteLLM falls back to chat-openrouter (openrouter/free). A normal request was served by Ollama. After the Ollama process was stopped, the debug log recorded the connection error, then Falling back to model_group = chat-openrouter, followed by a successful HTTP 200 response. The proof extract is results/task2-fallback-debug-extract.log.

## Task 3 - Locust load test

| Users | Completed requests | P50 (ms) | P95 (ms) | P99 (ms) |
|--|--:|--:|--:|--:|
| 5 | 5 | 91,000 | 95,000 | 95,000 |
| 10 | 30 | 25,000 | 51,000 | 53,546 |

The CPU worker queued requests under concurrency. At 10 users, P95 and P99 reached about 51-54 seconds, demonstrating that CPU decode is sequential rather than fully parallel. A specific improvement is moving inference to a GPU vLLM deployment with continuous batching.

## Run commands

ollama pull mistral:7b-instruct-q4_K_M
pip install litellm-proxy locust
litellm --config config.yaml --port 4000 --debug
locust -f locustfile.py --users 10 --spawn-rate 2

Secrets are excluded from the repository.
