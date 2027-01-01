# Contributing to Lumina

Start in the repository you want to change. Check its README and existing issues first. For a new feature, describe the problem and one example of how you’d use it before committing to a large change.

- **Bug reports** should include the version, the smallest steps that reproduce the problem, and what you expected to happen. Remove tokens, private addresses and player information from logs.
- **Pull requests** should address one change. Explain how you tested it and include a regression test for a bug when possible. Mention any changes to configuration or upgrade steps.
- **Security issues** go through [private reporting](https://github.com/LuminaMinecraft/.github/security/advisories/new).

For [slipway](https://github.com/LuminaMinecraft/slipway#developing), run `go test -race ./...` from the project root. For release behavior changes, describe what happens when an update fails as well as when it succeeds.

For [profile artwork](https://github.com/LuminaMinecraft/.github#pixel-art), include the renderer changes and generated files. Check the wordmark at phone width.
