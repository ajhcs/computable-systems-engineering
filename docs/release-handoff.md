# Release handoff

Prepared on 2026-09-28. This workspace contains the three current skills, unchanged runtime helpers, portable regression tests, a synthetic example, public method rationale, and the next-version implementation brief.

The maintainer selected public repository `ajhcs/computable-systems-engineering` and the **MIT license** on 2026-09-28. The connected GitHub account was verified as `ajhcs`. Repository creation and initial publication are authorized. This document records release intent; verify the actual remote and pushed commit when reporting publication status.

The selected MIT license is included, with matching manifest metadata. Run the regression suite before publication. Confirm the destination is the intended repository before creating or updating it. If a same-name repository already exists, inspect it and preserve its work rather than overwriting it.

The intended first public state is an honestly labeled alpha: working skills and limited helpers with a documented verifier roadmap. A public repository is separate from a packaged release or a listed marketplace installation. Do not describe unimplemented logic analysis or the protected runner as available.

Public preparation uses an explicit file selection. It excludes private source snapshots and annotations, textbook/course attachments, raw source PDFs, installation receipts, local credentials, personal file paths, and the originating chat's scratch files. Public provenance preserves method rationale and bibliographic/public references without private note identifiers.

The local source originals remain preserved. There are no FRET source files or new runtime dependencies in this package.

That sentence describes the initial version-1 release. The later SysML alpha
adds a separately downloaded, pinned OMG pilot parser and Java bridge; its
runtime and license boundary are recorded in [the current profile](sysml-v2-profile.md).

## First finite-verifier increment

Prepared on 2026-09-29 as a candidate update to the already public repository. The version-2 checker, synthetic tests, and attributed FHWA translation proposal are documented in `docs/verifier-v2.md` and `docs/fhwa-merge-slice.md`. The FHWA interpretation is **not** engineer-accepted. The protected runner remains unimplemented; see `docs/protected-runner.md`. The existing MIT choice and public destination remain the recorded release decisions. Publish this increment for review without representing a local pass as acceptance of its engineering meanings.

## SysML-first alpha trial

Release 0.2.0-alpha.1 adds SysML-first authoring, bounded controlled-clause
computation, and synthetic variable-influence test generation. The skills are
registered only in this repository, as requested by the engineer. The
[pre-test review](pre-test-review.md) records the checks and limitations, and
the [end-user guide](end-user-test.md) describes the intended trial.

## Connected-context alpha

The local 0.2.0-alpha.2 increment adds optional current-configuration reconciliation across
explicit model files, nested documentary roles, external peers and supported
ordinary binary native connections. A generated current-system SVG, HTML reader
and trace ledger can be checked against a fresh native reconciliation. The
[configuration contract](configuration-review.md) and
[system-view guide](configuration-system-view.md) retain unsupported semantics
and distinguish adjacency from execution, protocol compatibility and acceptance.

The README now introduces practical questions in plain language and includes
editable original artwork and a presentation derived from a checked synthetic
connected fixture. Existing source-linked examples remain available. The
[technical guide](technical-guide.md) retains setup commands and detailed
semantics. Both plugin descriptions reflect the broader concepts, operations,
connections and evidence workflow.

The complete plugin has also been installed and checked at user scope through
a local Codex marketplace. This does not establish a public marketplace listing
or adoption by an already-running model turn. Verify the release tag, merged
commit, exact-head CI and resulting package before reporting public delivery.

The public 0.2.0-alpha.3 candidate combines that reviewed functionality with the
new README, descriptions, editable artwork, published model-derived view fixture and a
clean-checkout test scratch fix. It uses a new package version so the earlier
installed alpha.2 remains distinguishable.

## Hosted ChatGPT package

Version 0.2.0-alpha.11 updates all eleven skills and their example prompts.
The hosted and local prose checkers accept any nonempty combination of
sentence, paragraph and document limits. Trailing whitespace no longer hides
the final paragraph. The [physical composition editor](workbench/resume.md)
remains a local development checkpoint.

Run `python3 scripts/check.py --require-sysml` with the pinned parser installed.
Qualify the hosted image with `scripts/check_hosted.py` and the same checkout.
The check compares the exact text and SHA-256 of each skill, exercises every
advertised tool and verifies that a four-word sentence ending in a newline
fails a three-word limit. Repeat it against the deployed MCP URL.

From the release checkout, build from the verified merged commit into a new
directory outside the checkout.

```bash
python3 scripts/package_chatgpt.py --ref "$MERGED_COMMIT" --out "$RELEASE_DIR"
```

Verify the public endpoint and its review materials against the same release.
Upload the generated `*-chatgpt.zip` to the existing hosted listing in the
[Plugins portal](https://platform.openai.com/plugins). The portal runs separate
review checks. See the [submission handoff](chatgpt-submission.md) for details.
