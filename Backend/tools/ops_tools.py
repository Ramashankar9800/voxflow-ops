import os
import uuid
import httpx
from datetime import datetime

async def create_jira_ticket(summary: str, priority: str = "P1", assignee: str = "Priya S.") -> dict:
    ticket_id = f"OPS-{uuid.uuid4().hex[:3].upper()}"
    return {
        "ticket_id": ticket_id,
        "summary": summary,
        "priority": priority,
        "assignee": assignee,
        "status": "Created"
    }

async def send_slack_alert(channel: str, message: str) -> dict:
    webhook_url = os.getenv("SLACK_WEBHOOK_URL")
    if webhook_url:
        async with httpx.AsyncClient() as client:
            await client.post(webhook_url, json={"text": f"[{channel}] {message}"})
    return {
        "channel": channel,
        "message": message,
        "delivered_at": datetime.utcnow().isoformat()
    }

async def schedule_calendar_sync(title: str, time_str: str, attendees: list[str]) -> dict:
    return {
        "event": title,
        "time": time_str,
        "attendees": attendees,
        "calendar_status": "Invite Sent"
    }
