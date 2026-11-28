# AI Project Review Board

Three perspectives. One better idea. A research prototype for role-based project deliberation, grounded in the original three-model Ollama notebook.

## Modes

| Mode | Models | Use |
| --- | --- | --- |
| Guided checklist | None | Instant, clearly labeled questions and next steps |
| Browser AI | Quantized Qwen2.5 0.5B Instruct via Transformers.js | Three distinct role prompts share one model; actual generation runs in a browser worker |
| Local Ollama | Llama 3.2, Phi-4 Mini, Gemma 3:4B | Original distinct-model architecture, local-only Python server |

Choose 1–3 rounds. Each role receives the project and up to four preceding reviewer turns, bounded to control resource usage. The research role chairs the final report. The original notebook's full conversation history and example report remain intact. Model judgments are subjective, not validated assessments; research novelty must be verified through independent literature search.

## Run locally

For static guided/browser modes: `python -m http.server 8000 --directory public`, then open http://localhost:8000.

For the original three-model workflow, install [Ollama](https://ollama.com/download), run `ollama pull llama3.2`, `ollama pull phi4-mini`, and `ollama pull gemma3:4b`. Start Ollama and run `python main.py`, then open http://127.0.0.1:7860 and select Local Ollama. Python 3.11+ is sufficient for the server; the notebook retains its existing uv dependencies (Python 3.12+). Models are unloaded after each local call to reduce memory pressure. Do not expose the local server publicly.

## Deploy on Vercel Hobby

Import the existing repository directly, framework Other, output directory `public`, no build command or environment variables. The web app requires no paid inference API, database, or server-side GPU. Browser AI downloads models and runtime from Hugging Face and jsDelivr. Initial downloads may be large and slower devices may struggle. Guided mode is independent of those downloads. The original Ollama models are not hosted on Vercel.

## Tests

- `node --test tests/core.test.mjs`
- `python -m unittest discover -s tests -v`
- Browser tests: `npm install --no-save --package-lock=false playwright@1.56.1`, `npx playwright install chromium`, `node --test tests/browser.test.mjs`
- Actual browser inference: `node --test tests/model-smoke.test.mjs` (network/model downloads required).

## Privacy and limitations

No account, analytics or persistent project storage. Browser and local inference run on the user's device, but third-party runtime/model downloads are required for browser AI. Review dependencies before entering confidential ideas. No web or literature retrieval; no guarantee of factuality, independence, or consensus. The local three-model path needs separate verification on a machine with installed models.

## Original research

- [Notebook](AI_Project_Review_Board.ipynb)
- [Original example review](project_review_report.md)
- Original README declared MIT; model licenses apply separately. See LICENSE.

Author: Sailesh Chikkam.
