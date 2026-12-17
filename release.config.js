/**
 * semantic-release configuration.
 *
 * fix: -> patch, feat: -> minor, BREAKING CHANGE: (or feat!:) -> major.
 * The custom headerPattern also accepts "BREAKING CHANGE: ..." as the first line of a
 * commit message, which the standard parser would otherwise ignore.
 */
const parserOpts = {
  headerPattern: /^(\w*|BREAKING CHANGE)(?:\((.*)\))?!?: (.*)$/,
  headerCorrespondence: ["type", "scope", "subject"],
  noteKeywords: ["BREAKING CHANGE", "BREAKING-CHANGE"],
};

const presetConfig = {
  types: [
    { type: "breaking change", section: "Breaking Changes" }, // the writer compares types in lower case
    { type: "feat", section: "Features" },
    { type: "fix", section: "Bug Fixes" },
  ],
};

module.exports = {
  branches: ["main"],
  plugins: [
    // 1) analyze the commits since the last release -> patch / minor / major / none
    [
      "@semantic-release/commit-analyzer",
      {
        preset: "conventionalcommits",
        parserOpts,
        releaseRules: [{ type: "BREAKING CHANGE", release: "major" }],
      },
    ],
    // 2) write the release notes (same parser, so BREAKING CHANGE commits get their own section)
    ["@semantic-release/release-notes-generator", { preset: "conventionalcommits", parserOpts, presetConfig }],
    // 3) add the notes to CHANGELOG.md
    ["@semantic-release/changelog", { changelogFile: "CHANGELOG.md", changelogTitle: "# Changelog" }],
    // 4) prepare step: write the new version into the VERSION file
    ["@semantic-release/exec", { prepareCmd: "python publish/bump_version.py ${nextRelease.version}" }],
    // 5) commit CHANGELOG.md and VERSION back to main ([skip ci] avoids an endless loop)
    [
      "@semantic-release/git",
      {
        assets: ["CHANGELOG.md", "VERSION"],
        message: "chore(release): ${nextRelease.version} [skip ci]\n\n${nextRelease.notes}",
      },
    ],
    // 6) create the vX.Y.Z tag and a GitHub release
    "@semantic-release/github",
  ],
};
