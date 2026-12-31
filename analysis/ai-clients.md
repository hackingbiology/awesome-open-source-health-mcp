# What each AI allows

Consumer apps, read on official pages on 2026-12-31. **?** means that no official page was found: it is not a no. Nothing was tried on a phone yet.

| | Claude | ChatGPT | Gemini | Vibe (Mistral, once Le Chat) | Qwen (千问) | DeepSeek |
|---|---|---|---|---|---|---|
| Photos | yes | yes | yes | yes | yes | ? |
| PDF | yes | yes | yes | yes | yes | yes |
| Video file | ? | ? | yes | ? | ? | ? |
| Live video | ? | limited | ? | ? | ? | ? |
| Own instructions file (skill) | yes | ? | yes | limited | ? | ? |
| Own MCP address | yes | limited | limited | yes | ? | ? |
| MCP on the phone | yes | ? | limited | ? | ? | ? |
| MCP cards | yes | yes | ? | ? | ? | ? |
| Scheduled tasks | ? | limited | yes | yes | yes | ? |

## Conditions and sources

### Claude

- **Photos**: yes.  ([source](https://support.claude.com/en/articles/8241126-upload-files-to-claude))
- **PDF**: yes.  ([source](https://support.claude.com/en/articles/8241126-upload-files-to-claude))
- **Video file**: not known. The page lists image and document formats, no video. ([source](https://support.claude.com/en/articles/8241126-upload-files-to-claude))
- **Own instructions file (skill)**: yes. All plans, from the web or the desktop app. Code execution must be on. ([source](https://support.claude.com/en/articles/12512180-use-skills-in-claude))
- **Own MCP address**: yes. All plans. One added by hand on the Free plan. Added from a computer. ([source](https://support.claude.com/en/articles/11175166))
- **MCP on the phone**: yes.  ([source](https://claude.com/docs/connectors/getting-started))
- **MCP cards**: yes. Web, desktop, iOS and Android. ([source](https://claude.com/docs/connectors/interactive))

### ChatGPT

- **Photos**: yes. Limited on Free. ([source](https://chatgpt.com/pricing))
- **PDF**: yes. Limited on Free. ([source](https://chatgpt.com/pricing))
- **Live video**: limited. Plus and Pro, on the phone. ([source](https://chatgpt.com/pricing))
- **Own instructions file (skill)**: not known. The price table says yes for all plans, the help page speaks only of business plans. ([source](https://help.openai.com/en/articles/20001066-skills-in-chatgpt))
- **Own MCP address**: limited. Plus and Pro, with Developer mode. Not on Free and Go. Added from the web only. ([source](https://help.openai.com/en/articles/12584461))
- **MCP cards**: yes.  ([source](https://modelcontextprotocol.io/extensions/client-matrix))
- **Scheduled tasks**: limited. Not on Free. ([source](https://chatgpt.com/pricing))

### Gemini

- **Photos**: yes.  ([source](https://support.google.com/gemini/answer/14903178))
- **PDF**: yes.  ([source](https://support.google.com/gemini/answer/14903178))
- **Video file**: yes. 5 minutes in total without a plan, 1 hour with a paid plan. ([source](https://support.google.com/gemini/answer/14903178))
- **Own instructions file (skill)**: yes. 18 or over. From the web or the Mac app, not from the phone. ([source](https://support.google.com/gemini/answer/17094296))
- **Own MCP address**: limited. Only in the United States, in English, 18 or over, personal account. ([source](https://support.google.com/gemini/answer/17209137))
- **MCP on the phone**: limited. Same limits, after adding it on the web. ([source](https://support.google.com/gemini/answer/17209137))
- **Scheduled tasks**: yes.  ([source](https://support.google.com/gemini/answer/17094296))

### Vibe (Mistral, once Le Chat)

- **Photos**: yes. PNG, JPEG, WebP, GIF. ([source](https://docs.mistral.ai/vibe/work/web/files-and-canvas))
- **PDF**: yes.  ([source](https://mistral.ai/pricing))
- **Own instructions file (skill)**: limited. Written in the editor of Vibe, or made from a chat. No upload of a file described. ([source](https://docs.mistral.ai/vibe/work/web/skills))
- **Own MCP address**: yes. Beta. On Free, Pro and Max the owner of the account adds it. ([source](https://docs.mistral.ai/vibe/work/web/connectors/mcp-connectors))
- **Scheduled tasks**: yes. The number depends on the plan. ([source](https://docs.mistral.ai/vibe/work/web/scheduled-tasks))

### Qwen (千问)

- **Photos**: yes. The Chinese app takes up to 10 documents or images at a time. ([source](https://apps.apple.com/cn/app/id6466733523))
- **PDF**: yes.  ([source](https://apps.apple.com/cn/app/id6466733523))
- **Own instructions file (skill)**: not known. The app offers chosen skills. Upload of an own one is documented only for developers.
- **Own MCP address**: not known. Documented only on the platform for developers.
- **Scheduled tasks**: yes. In the Chinese app. ([source](https://apps.apple.com/cn/app/id6466733523))

### DeepSeek

- **Photos**: not known. The app takes image files, but the text is extracted from them: a photo of a label may not be read. The press wrote of an image mode in test in June 2026. ([source](https://api-docs.deepseek.com/updates))
- **PDF**: yes.  ([source](https://api-docs.deepseek.com/updates))
- **Own MCP address**: not known. No official page found for the chat app.

This table comes from [clients.json](https://github.com/hackingbiology/biohackit/blob/main/skills/clients.json) of biohack.it, where it is kept up to date.
