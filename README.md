# Zylora templates

Official starting points for [Zylora](https://zylora.dev) serverless GPU functions.

| Template | What you get | Mode | Plan |
|---|---|---|---|
| [`hello`](hello) | A minimal Python function | function | Free |
| [`llama-cpp`](llama-cpp) | OpenAI-compatible chat API for a GGUF model | container | Hacker |
| [`vllm`](vllm) | OpenAI-compatible chat API served by vLLM | container | Hacker |
| [`embeddings`](embeddings) | OpenAI-compatible embeddings (Text Embeddings Inference) | container | Hacker |
| [`whisper`](whisper) | Speech to text with faster-whisper | function | Free |
| [`image`](image) | Image generation with Stable Diffusion XL | function | Free |

## Use one

```sh
zy init --template vllm --name my-llm --set model=Qwen/Qwen2.5-1.5B-Instruct
zy deploy
```

Or pick it on the Templates page of the dashboard.

## Layout

Each folder holds `zylora.template.toml` (id, version, GPUs, parameters, files) and the files it
lists. `{{project}}`, `{{function}}`, `{{gpu}}` and `{{<parameter>}}` are filled in when the
project is created.

The CLI and the API currently ship a copy of these templates, so a change here reaches users with
the next release of each.

## License

MIT
