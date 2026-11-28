# Deployment

[Open the working application](https://boston-housing-lab.pages.dev). The hosted page runs the actual frozen forest on new inputs in the browser. It is no longer a recorded-only report.

## Cloudflare Pages

- Root: repository root.
- Build: `python3 scripts/build_demo.py`.
- Output: `site`.
- Backend, database, API keys and model training: none.

The build packages `browser/` and existing published evaluation evidence. `browser/model.json` is the derived numeric forest export. Do not publish `runtime/model.pkl`, raw data or a virtual environment. The visitor downloads the public numeric weights and evaluates the model locally.

```sh
npm ci --ignore-scripts
npm test
python3 scripts/build_demo.py
python3 scripts/check_demo.py
npx wrangler pages deploy --force site --project-name boston-housing-lab --branch main
```

Direct-upload deployments require publishing again after source changes. The GitHub `demo package` workflow tests and packages the app; it does not store Cloudflare credentials. The `--force` flag selects Pages rather than Wrangler’s automatic Workers migration.

## Refreshing the public model

Export only from the trusted existing local checkpoint with `scripts/export_browser.py --checkpoint PATH`. This explicit development step requires the documented Python environment. It does not train, select or evaluate a new model. Review and commit the numeric model and Python-reference parity fixtures together. Normal Pages builds never deserialize a pickle or fetch training data.

## Verification

- 400 generated/boundary-case predictions exactly match the frozen Python pipeline.
- Invalid, excluded, nonfinite and out-of-range inputs are rejected.
- A DOM test drives the actual form, changes RM and checks that a new prediction appears.
- Static output checks cover links, asset sizes and headers.

The dataset is retired and biased; outputs remain historical teaching values, not current property valuations. The local Python implementation is retained for reproducibility. Browser visual/device QA is reported separately from the DOM and numerical checks.
