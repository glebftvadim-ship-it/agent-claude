# agent-claude

Минимальный пример агента, который вызывает Claude (claude-opus-4.5) через Anthropic SDK.

Как использовать:
1. Добавьте секрет `ANTHROPIC_API_KEY` в Settings → Secrets.
2. Локально:
   - `pip install -r requirements.txt`
   - `export ANTHROPIC_API_KEY="ваш_ключ"` (или в Windows: `$env:ANTHROPIC_API_KEY="ваш_ключ"`)
   - `python agent.py "Ваш запрос"`
3. GitHub Actions автоматически запустит workflow на push в main. Можно запустить вручную через Actions → Run workflow.