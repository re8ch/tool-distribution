# Channel staging

The Claude directory tracks the default branch and reads plugins/re8ch-tenant.
Keep main at d378e8e while the 1.0.7 appeal remains available. Saving a different
branch in the directory starts a new scan even though the live version stays up.
Do not merge this preparation branch or change the default branch during that window.

Use a full clone with the release branches fetched. On the preparation branch run
`python3 scripts/stage_channels.py`. This builds from committed HEAD in a clean
directory. It only writes local refs/staging/* after validation. Compare each
candidate with its remote release branch before a separate, explicit promotion.
Use a normal fast-forward push for a single reviewed change. Never merge a
package-only tree into main. No marketplace is switched by staging a branch.

- Claude stays pinned to the original full commit, including its marketplace and path.
- Codex and Cursor keep their own marketplace files and relative plugin paths.
- OpenAI is an unpacked review candidate. The published version is managed separately.
- Antigravity is a standalone plugin root. Keep the submitted immutable URL intact.
- WorkBuddy contains the public connector bundle.
- Doubao contains the app project. Coze and Qwen contain listing materials.

After the appeal is settled, recheck the directory's active version and outstanding
publish requests before changing the tracked branch. Keep the same listing and path.
A switch back also causes a scan. Do not use delisting as a rollback.

## Release plan during the hold

Run the read-only plan from prep/platform-release-branches with
`python3 scripts/channel_release.py` locally. Review the diff
with `git diff origin/release/cursor refs/staging/cursor`, substituting the
desired channel. After review, `python3 scripts/channel_release.py --promote cursor`
rebuilds the committed preparation tip, skips unchanged content, pushes only the
selected branch by fast-forward and verifies the remote SHA. Use a clone with
write access for promotion. Claude and main are excluded from the command.
