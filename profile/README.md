<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pitcrew-ci/.github/main/brand/banners/banner-org-dark.svg">
  <img src="https://raw.githubusercontent.com/pitcrew-ci/.github/main/brand/banners/banner-org.svg" alt="PitCrew: Faster CI jobs in any CI system or shell." width="100%">
</picture>

**PitCrew makes CI jobs faster and measures the result.** The tools work in any CI system and in a shell. The GitHub Action is one integration.

## Measured speed-ups

These numbers are measured on GitHub-hosted runners. Each number has a public run.

| Change in the job | Result | Run |
| --- | --- | --- |
| A database that starts in a step, not as a `services:` entry | 45 % to 51 % less job time | [47446446819](https://github.com/pitcrew-ci/bench/actions/runs/47446446819) |
| A restored `node_modules` folder, not `npm ci` | 37 % to 61 % less time for the restore, the install and the first project command | [47441940519](https://github.com/pitcrew-ci/bench/actions/runs/47441940519) |
| A kept Go test cache (x64) | 39 % less time for the test job of `pit` | [47449677986](https://github.com/pitcrew-ci/pit/actions/runs/47449677986), [47450895351](https://github.com/pitcrew-ci/pit/actions/runs/47450895351) |

The [recipes](https://pitcrew-ci.dev/recipes/) give the method and the limits of each number.

## Repositories

| Repository | What it is |
| --- | --- |
| [`pit`](https://github.com/pitcrew-ci/pit) | Make CI jobs faster and measure them. One static binary for any CI system or shell. |
| [`action`](https://github.com/pitcrew-ci/action) | GitHub Action that installs pit and runs it in a workflow. |
| [`libnosync`](https://github.com/pitcrew-ci/libnosync) | Library that skips fsync calls in CI jobs where data loss is safe. |
| [`runner-probe`](https://github.com/pitcrew-ci/runner-probe) | Reads facts about a CI runner: CPU, disks, file system, clock. |
| [`docs`](https://github.com/pitcrew-ci/docs) | Source of the PitCrew docs site, pitcrew-ci.dev. |
| [`bench`](https://github.com/pitcrew-ci/bench) | Public benchmarks of CI speed-ups, each with a run id. |
| [`homebrew-tap`](https://github.com/pitcrew-ci/homebrew-tap) | Homebrew tap for pit. |

## Install

Use one of these ways to install `pit`.

- Homebrew (macOS and Linux): `brew install --cask pitcrew-ci/tap/pit`
- Release archive: download it from the [releases of pit](https://github.com/pitcrew-ci/pit/releases).
- Go: `go install github.com/pitcrew-ci/pit/cmd/pit@latest`
- Container image: `ghcr.io/pitcrew-ci/pit`

In a GitHub Actions workflow, add this step:

```yaml
steps:
  - uses: pitcrew-ci/action@v0
```

In a different CI system or in a shell, `pit` prints `export` lines. Use `eval` to set them in the shell.

## Docs

The docs are at [pitcrew-ci.dev](https://pitcrew-ci.dev).
