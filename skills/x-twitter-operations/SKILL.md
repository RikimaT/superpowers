---
name: x-twitter-operations
description: "Use this skill when the user wants to interact with X (Twitter) — searching posts, creating tweets, liking, reposting, or analyzing trends — via the xmcp MCP server."
---

# X Operations via xmcp MCP Server

Perform X (Twitter) operations through the official xmcp MCP server running locally.

## Prerequisites Check

Before attempting any X operation, verify the xmcp server is available:

1. Check that `xmcp` appears in the MCP server list
2. If not connected, instruct the user to start the server:
   ```bash
   cd ~/path/to/xmcp && source .venv/bin/activate && python server.py
   ```
3. If not registered with Claude Code, instruct the user to run:
   ```bash
   claude mcp add xmcp --transport http http://127.0.0.1:8000/mcp
   ```

For first-time setup, refer the user to: `docs/x-mcp-setup.md`

## Available Tools (via xmcp MCP)

| Tool | Purpose |
|------|---------|
| `getUsersMe` | Get authenticated user's profile |
| `searchPostsRecent` | Search recent posts by keyword/hashtag |
| `createPosts` | Create a new post (tweet) |
| `likePost` | Like a post by ID |
| `repostPost` | Repost (retweet) a post by ID |
| `deletePostById` | Delete a post by ID |
| `getUsersIdTimeline` | Get a user's timeline |
| `getMentionsTimeline` | Get mentions for authenticated user |

## Operation Patterns

### Research / Search

When the user wants to research a topic on X:

1. Use `searchPostsRecent` with relevant query terms
2. Summarize key themes and notable posts
3. Offer to like or repost specific results
4. Suggest follow-up searches for deeper analysis

**Query tips:**
- Exclude reposts: `"Claude Code" -is:retweet`
- Filter by language: `"AI" lang:ja`
- Hashtag search: `#ClaudeCode`
- Use `start_time` / `end_time` parameters for date ranges

### Composing Posts

When the user wants to post to X:

1. Draft the post content (max 280 characters)
2. Show the draft to the user for approval **before posting**
3. Warn if content seems promotional, sensitive, or could violate X's terms
4. Use `createPosts` only after explicit user confirmation
5. Report back the post URL/ID after success

<HARD-GATE>
Never post to X without explicit user confirmation of the exact text.
</HARD-GATE>

### Engagement (Like / Repost)

When the user wants to engage with posts:

1. Get the post ID (from search results or user input)
2. Confirm the intended action with the user
3. Execute `likePost` or `repostPost`
4. Confirm success

### Profile & Analytics

1. Use `getUsersMe` to get the authenticated user's details
2. Use `getUsersIdTimeline` with the user's ID for their recent posts
3. Analyze engagement patterns, posting frequency, or topic clusters

## Rate Limits & Best Practices

- **Basic tier:** Limited API calls per month — batch operations where possible
- **Search:** Use specific queries to avoid wasting quota on irrelevant results
- **Posting:** Never auto-post without human review
- **OAuth tokens:** Stored only in memory — server restart requires re-authentication via browser

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| `Connection refused` | xmcp server not running | Start server: `python server.py` |
| `401 Unauthorized` | OAuth token expired | Restart server to re-authenticate |
| `429 Too Many Requests` | Rate limit hit | Wait and retry; reduce query frequency |
| `403 Forbidden` | App permissions issue | Ensure `Read and Write` is set in Developer Portal |
| Tool not found | Tool not in ALLOWLIST | Add tool name to `X_API_TOOL_ALLOWLIST` in `.env` |
