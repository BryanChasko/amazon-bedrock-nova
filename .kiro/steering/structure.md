# Project Structure

```
amazon-bedrock-nova/
  .kiro/                    # Kiro CLI workspace steering
    steering/               # Steering files for this workspace
    AGENTS.md               # Agent routing directives
  .squad/                   # GitHub Copilot squad configs
  .github/
    copilot-instructions.md # Copilot CLI instructions
    workflows/              # GitHub Actions CI/CD
  GEMINI.md                 # Gemini CLI coordinator config
  README.md                 # Project overview
```

## Cross-System Layout

- macOS ~/.kiro/agents/: Haunting agent source of truth
- ROCm-AIBOX ~/.kiro/agents/: Synced via hcom-bridge-relay
- ROCm-AIBOX /home/bryanchasko/providers/amazon-bedrock-nova/: This project workspace

## Naming Conventions

- Agent slugs: `<type>-<persona>-<domain>-<role>` (4-tier hyphenated)
- Steering files: `<domain>-<topic>.md` (kebab-case)
- MCP launchers: `/home/bryanchasko/mcp-launchers/<server>.sh`
