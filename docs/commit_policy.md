Git 提交策略 — 手动提交优先

目的：
- 本仓库采用"手动提交优先"的策略，避免自动化或机器人在未人工复核的情况下直接提交变更到分支，从而降低意外改动风险并提高审查质量。

规则：
- 默认情况下，任何 git commit 操作将被阻止，直到开发者显式允许提交。
- 若需在自动化环境中临时允许提交，请在运行环境中设置环境变量：
  - Linux/macOS: export GIT_ALLOW_COMMIT=1
  - Windows PowerShell: $env:GIT_ALLOW_COMMIT = '1'
- 手动提交流程：
  1. git add <files>
  2. 检查变更： git status; git diff --staged
  3. git commit -m "<your message>"

合并规则：
- 允许直接向 main 分支推送和合并，不要求必须通过 Pull Request 才能合并提交。
- 开发者可以选择直接 push 到 main 分支，也可以选择通过 PR 进行代码审查（推荐但非强制）。

安装说明（本地一次性操作）：
- 本仓库的 hooks 路径已在本地配置为 .githooks（git config core.hooksPath .githooks）以便使用仓库内脚本作为钩子（此配置为本地设置，不会自动推送到远端）。

操作提示：
- 若你希望 Assistant 或 CI 能够自动提交，请在 CI 环境变量中设置 GIT_ALLOW_COMMIT=1，或在需要自动化的脚本中临时设定该变量。

附录：可选绕过方法
- 如果确实需要绕过（仅在受信任的自动化中）：在提交前设置环境变量，然后运行提交命令。

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>