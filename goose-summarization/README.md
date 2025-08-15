# Goose Summarization Analysis

Created this by taking a canonical real session jsonl file: `20250813_135653.jsonl` and then summarizing it with three different versions of goose via

```cargo run --bin goose session -r -n 20250813_135653```

* Main
* With https://github.com/block/goose/pull/4113
* With 1.3.0 of goose

The summaries it generated from the session are in `markdown-summaries`
