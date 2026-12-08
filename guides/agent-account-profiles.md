# Agent account profiles

Use separate profiles to keep personal and work accounts distinct while using the same tools. The portable examples below target Linux or macOS with Zsh and installed `claude`, `codex`, and `gh` commands.

## Set up on another computer

The following command names and directory names are **proposed examples**, not built-in commands or requirements. The examples use `claude-team` and `codex-personal` to mirror one possible setup; choose names and account roles that fit your own machine. The snippets define Zsh functions, not shell aliases. The default `claude` and `codex` commands are provided by the installed tools.

First check whether the names already exist with `whence -v claude claude-team codex codex-personal` in Zsh. If a proposed name is already defined, inspect its definition (for example, `functions claude-team` for a function or `alias claude-team` for an alias) and choose another name or adapt the existing definition. Use your chosen names and corresponding paths consistently throughout the examples below.

To keep existing default profiles and add a second profile for each tool, add the functions below to `~/.zshrc`, then open a new terminal or run `source ~/.zshrc`:

```sh
# A second Claude account; the default `claude` remains unchanged.
claude-team() {
  CLAUDE_CONFIG_DIR="$HOME/.claude-team" command claude "$@"
}

# A second Codex account; the default `codex` remains unchanged.
codex-personal() {
  CODEX_HOME="$HOME/.codex-personal" command codex -c 'cli_auth_credentials_store="file"' "$@"
}
```

Create the Codex directory before its first use, then sign in separately to the intended accounts:

```sh
mkdir -p "$HOME/.codex-personal"
chmod 700 "$HOME/.codex-personal"
claude-team                 # Follow the login prompts for the second account.
codex-personal login        # Sign in to the personal account.
codex-personal login status
```

Each separate directory starts with its own settings and state. Add any desired settings, skills, or integrations deliberately; do not copy authentication files or assume the default profile's permissions are appropriate for another workspace. If you share configuration using symlinks, edits affect both profiles. File-based Codex authentication stores sensitive credentials in the profile directory; protect it and never commit it. Organization policies may restrict login methods or workspace selection.

### Optional: share configuration between accounts

You can keep separate logins while sharing selected configuration and skills. The following examples link from the second profile to the default profile on Linux or macOS. They assume the corresponding source files and directories already exist. The checks prevent replacing an existing file, directory, or symlink; if a destination already exists, review it and move or merge it manually before linking.

For Codex, share the main configuration, instructions, and skills:

```sh
mkdir -p "$HOME/.codex-personal"
for entry in config.toml AGENTS.md skills; do
  source_path="$HOME/.codex/$entry"
  target_path="$HOME/.codex-personal/$entry"
  if [[ -e "$source_path" && ! -e "$target_path" && ! -L "$target_path" ]]; then
    ln -s "$source_path" "$target_path"
  fi
done
```

If appropriate for both accounts, the same pattern can also share `hooks.json`, `rules`, and `plugins`. Review shared configuration first: it can include permissions, integrations, local paths, and settings tied to a specific workspace. Sharing `config.toml` does not share every Codex setting: other files and environment variables may still differ.

For Claude Code, optionally share user instructions and skills while keeping the team account's settings separate:

```sh
mkdir -p "$HOME/.claude-team"
for entry in CLAUDE.md skills; do
  source_path="$HOME/.claude/$entry"
  target_path="$HOME/.claude-team/$entry"
  if [[ -e "$source_path" && ! -e "$target_path" && ! -L "$target_path" ]]; then
    ln -s "$source_path" "$target_path"
  fi
done
```

To also share Claude user settings, use the same pattern for `settings.json` after reviewing its permissions and integrations. Project-level instructions and configuration in a repository can also be used by both accounts when they work in that repository, subject to each tool's trust and configuration rules.

Verify the links with `ls -l ~/.codex-personal ~/.claude-team`, then start each profile and check that the expected instructions and skills are available. Edits through either link change the same source. Leave authentication files, session histories, and other account-specific state unlinked.

For GitHub, sign in to both accounts with `gh auth login` and inspect `gh auth status`. Then switch using `gh auth switch --user <github-username>`. Switches affect the active account for the host, not a single directory. Environment variables such as `GH_TOKEN` can override the stored account selection for a process. Configure and check Git author identity and SSH keys separately for each workspace.

### Verify

- Run `claude-team` and check `/status` for the intended account; check the default `claude` profile separately.
- Run `codex-personal login status` and `codex login status` to check authentication. Confirm the intended account or workspace in the client when needed; login status alone may only report the authentication method.
- Run `gh auth status` to see the active GitHub account, and inspect `git config --get user.email` and `git remote -v` within each repository.

## References

- [Claude Code authentication](https://code.claude.com/docs/en/authentication#log-in-with-multiple-accounts): separate directories do not isolate two keyless Claude Console sign-ins.
- [Codex profiles](https://learn.chatgpt.com/docs/config-file/config-advanced#profiles): `--profile` selects a configuration layer and is different from a separate `CODEX_HOME` for another login.
- [Codex authentication](https://learn.chatgpt.com/docs/auth?surface=cli) and [GitHub CLI account switching](https://cli.github.com/manual/gh_auth_switch).

## Keeping profiles safe

Do not commit authentication files, API keys, access tokens, session histories, or private organizational configuration. For example, Codex's file-based `auth.json` contains credentials. Share instructions and sanitized examples rather than copies of live state.
