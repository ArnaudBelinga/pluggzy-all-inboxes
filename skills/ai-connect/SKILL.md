---
name: ai-connect
description: >-
  Connect the user's inboxes through Pluggzy so the other ai- skills can read
  their messages. Use when the user says "connect my inboxes", "connect WhatsApp",
  "can you read my messages", "set up Pluggzy", or runs /ai-connect.
---

# ai-connect

Read `pluggzy.md` in this folder first.

1. **Check.** Pluggzy tools already here? Call `list_accounts` and go to step 4.
2. **Add it to the app they are in.**

   | app | how |
   | --- | --- |
   | Claude (web, desktop, mobile) | Customize, Connectors, Add custom connector, URL `https://pluggzy.com/mcp` |
   | ChatGPT | Plugins, search Pluggzy, install |
   | Claude Code | installed as a plugin: `/mcp`, pick pluggzy, Authenticate. Otherwise `claude mcp add --transport http pluggzy https://pluggzy.com/mcp` first |
   | Other apps | remote MCP server at `https://pluggzy.com/mcp` |

   Something looks different? Follow https://pluggzy.com/docs.
3. **Reading only is a good start.** Tell them they can leave out the **Send
   messages & posts** permission, and add it the day they want to answer from here.
   Then `connect_account` gives one link per app. Start with the inbox where they
   forget the most people.
4. **Prove it.** Say what is connected, without opening a conversation:

```
CONNECTED   WhatsApp, Gmail, Instagram     reading only
NOT YET     LinkedIn, Telegram, Outlook

Ask me "who is waiting for me?"
```

Never ask for a password or a login code in the chat. To disconnect:
https://pluggzy.com/apps
