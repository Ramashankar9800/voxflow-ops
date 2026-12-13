WRITE_ACTIONS = {"create_jira_ticket", "send_slack_alert", "schedule_calendar_sync", "send_email"}

def check_guardrail(tool_name: str, confirmed: bool = False) -> dict:
    if tool_name in WRITE_ACTIONS and not confirmed:
        return {
            "status": "PENDING_CONFIRMATION",
            "message": f"Action '{tool_name}' modifies external systems. Say 'Confirm' to proceed."
        }
    return {"status": "APPROVED"}
