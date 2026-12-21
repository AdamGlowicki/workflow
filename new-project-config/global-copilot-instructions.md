# Global Copilot instructions for WebStorm

Use the global starter when the workflow repository should guide Copilot across WebStorm workspaces without adding workflow files to each project.

## What goes where

- The canonical workflow remains in this repository: `AGENTS.md`, `instructions/`, `agents/`, `skills/`, and `templates/`. Keep these together so referenced procedures remain accessible.
- The reusable short starter is `new-project-config/global-copilot-instructions-template.md`.
- The PowerShell installer is `new-project-config/Install-GlobalCopilotInstructions.ps1`.
- The installer writes `agent-workflow.instructions.md` to the configured instructions directory. By default, it uses `%USERPROFILE%\.copilot\instructions`, which expands to `C:\Users\<user>\.copilot\instructions`.
- The starter contains the absolute path to this repository's `AGENTS.md`. Keep this repository at a stable path; rerun the installer if you move it.

## Install from PowerShell

Open PowerShell in the root of this repository and run:

```powershell
.\new-project-config\Install-GlobalCopilotInstructions.ps1
```

If script execution is blocked, follow your organization's PowerShell policy rather than bypassing it. You can also create the destination directory and copy the starter manually, replacing `{{WORKFLOW_AGENTS_PATH}}` with the full path to this repository's `AGENTS.md`.

The script does not overwrite an existing starter by default. To replace it, review the existing file and run:

```powershell
.\new-project-config\Install-GlobalCopilotInstructions.ps1 -Force
```

With `-Force`, the existing file is backed up alongside the new one. To install into a different instructions directory shown by WebStorm, pass its absolute path:

```powershell
.\new-project-config\Install-GlobalCopilotInstructions.ps1 -Destination "C:\Users\<user>\.copilot\instructions"
```

## Verify in WebStorm

In WebStorm's GitHub Copilot settings, confirm that the Instructions directory points to the destination used above and that the generated `agent-workflow.instructions.md` is listed or loaded. Start a new Copilot chat and ask it to identify the workflow's mode-selection rule from the referenced `AGENTS.md`; verify that the answer matches the file. If WebStorm does not load files from that directory, use the global-instructions mechanism exposed by the installed plugin version and preserve the same starter text there.

Global instructions apply across workspaces. They direct Copilot to the canonical workflow but do not guarantee that the agent follows it or that a referenced path remains available.
