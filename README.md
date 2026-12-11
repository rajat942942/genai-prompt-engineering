# GenAI Prompt Engineering

Versioned prompt patterns and fast deterministic tests. The examples deliberately run without an LLM provider or API key, so tests are repeatable and do not send data externally.

## Setup and run

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pytest
python -m prompts.cli examples/request.json
```

The CLI renders the prompt template; it does not call a model. `promptfooconfig.yaml` provides a small Promptfoo configuration for later provider-backed evaluation. Install Promptfoo separately and configure provider credentials through its supported environment/secret mechanism only if you choose to run it.

## Intended use and limitations

Prompts are instructional examples, not guarantees of correctness, safety, or model behavior. Test outputs against the actual provider/model/version and task data before use. Do not send sensitive or personal data to an unapproved provider.

## AI-assisted disclosure

Initial prompt examples, code, tests, and prose were AI-assisted and reviewed against the local tests. The checks verify rendering and required instructions only; no LLM output, quality, robustness, or safety behavior has been measured. Example input is synthetic. Review and adapt all generated content before relying on it.

## License

MIT.
