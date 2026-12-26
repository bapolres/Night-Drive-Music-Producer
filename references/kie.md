# Kie.ai via MCP

Check https://kie.ai/cli and https://docs.kie.ai/suno-api/generate-music before changing the mapping. The compiler emits a candidate music input, not the outer MCP call. No network requests are made by the Python code.

1. Confirm the host exposes Kie tools. Keep credentials in the host secret store. Discover the music endpoint via kie_list_models and inspect kie_model_spec. Verify V6_1 vocal custom generation, wrapper keys, field casing, limits and required callbacks. If absent or ambiguous, deliver the preview with the exact blocker. Never guess a model slug or silently substitute another provider.
2. Map only supported fields. Send lyrics as lyrics, keep production notes in style. Do not duplicate lyrics in prompt. Validate title up to 80 characters, lyrics 5000, style 1000, duration 10–360 seconds. Fix schema mismatches before execution. Use only an approved callback destination if required.
3. Check kie_pricing and kie_credit_balance. Report intended task count and total cost. Default max_mode false. Max mode costs twice the corresponding standard request. Only use it within explicit authorization. A request for a prompt or a preview never authorizes spend.
4. With authorization and sufficient balance submit once via kie_submit_task. Save task ID immediately to the private review. Use kie_task_status with the returned ID and service retry interval. If no interval is provided, poll after 10, 20, then 30 seconds at a time for up to five minutes. On timeout retain pending state and resume by ID. On uncertain submission check history before any retry. Never charge again automatically.
5. On success record all take IDs. Store authorized downloads privately and run the listening pass. On failure report sanitized error and one corrective action. Do not log tokens or temporary URLs.

If MCP is unavailable, stop after the offline preview. For a host without Python, manually mirror templates/preview.json, checking every field against the brief and the live schema.
