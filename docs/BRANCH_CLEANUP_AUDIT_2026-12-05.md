# Remote branch cleanup audit — 2026-12-05

This audit covers the remote branches present on 2026-12-05. The GitHub connection available in this workspace can inspect branches and PRs but does not expose a delete-branch/ref operation. No remote branch has been deleted.

## Safe cleanup candidates

These branches have no commits ahead of current `main` and their associated work is merged or superseded:

| Repository | Branch | Evidence |
|---|---|---|
| The-CurioKids-Club | `feature/thumbnail-language-badges` | 0 ahead / 54 behind; no open PR |
| The-CurioKids-Club | `feature/thumbnail-language-badges-v2` | 0 ahead / 46 behind; PR #14 merged |
| The-CurioKids-Club | `feature/topic-banner-over-scene` | 0 ahead / 16 behind; PR #25 merged |
| The-CurioKids-Club | `fix/radar-off-channel-string-2026-11` | 0 ahead / 29 behind; PR #18 merged |
| youtube-studio-automation | `feature/classic-topic-banner` | 0 ahead / 6 behind; PR #19 merged |
| youtube-studio-automation | `fix/radar-off-channel-string-2026-11` | 0 ahead / 17 behind; PR #13 merged |

## Preserve

- Both `feat/shared-growth-audit-2026-11` branches: open draft PRs #13 (CurioKids) and #11 (AInation).
- Both `docs/channel-growth-roadmap-2026-11` branches: open draft PRs #9 and #10.
- CurioKids `feature/language-title-badges-v2`: open draft PR #12.
- CurioKids `feature/language-title-badges`: closed unmerged PR #11 and 17 commits ahead; inspect/salvage before deletion.
- CurioKids `feature/modern-visual-engine`: 85 commits ahead; contains substantial unique work despite divergence.
- AInation `feature/visual-explanation-engine`: PR #21 merged, but branch remains 17 commits ahead / 4 behind; contains later unmerged road-scene work.
- AInation `fix/aination-weekly-art-discovery-2026-12`: active task branch.

## Already absent

The old branches `feat/growth-unmapped-review`, `feat/youtube-growth-engine`, `fix/analytics-push-paths`, and AInation `fix/episode-id-case-insensitive` were not present in the current branch listings; no deletion is needed for them.

## Manual deletion

Delete only the six safe candidates above from each repository's GitHub **Branches** page after confirming they are still present. Keep the preserve list intact until its open work is merged or explicitly abandoned.
