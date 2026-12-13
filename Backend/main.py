import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from google.genai import types
from agent.guardrails import check_guardrail
from tools.ops_tools import create_jira_ticket, send_slack_alert, schedule_calendar_sync

app = FastAPI(title="VoxFlow Ops Agent")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

TOOL_REGISTRY = {
    "create_jira_ticket": create_jira_ticket,
    "send_slack_alert": send_slack_alert,
    "schedule_calendar_sync": schedule_calendar_sync,
}

class CommandRequest(BaseModel):
    transcript: str
    confirmed: bool = False

@app.get("/")
def health_check():
    return {"status": "VoxFlow Ops API is running"}

@app.post("/api/execute")
async def execute_voice_command(req: CommandRequest):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Decompose this ops voice command into tool calls: '{req.transcript}'",
        config=types.GenerateContentConfig(
            system_instruction="You are VoxFlow Ops, an enterprise voice workflow agent. Map user speech to Jira, Slack, and Calendar tools.",
            tools=[create_jira_ticket, send_slack_alert, schedule_calendar_sync],
            temperature=0.1,
        ),
    )

    execution_plan = []
    for candidate in response.candidates:
        for part in candidate.content.parts:
            if part.function_call:
                fn_name = part.function_call.name
                fn_args = dict(part.function_call.args)
                gate = check_guardrail(fn_name, confirmed=req.confirmed)

                if gate["status"] == "PENDING_CONFIRMATION":
                    execution_plan.append({
                        "tool": fn_name,
                        "args": fn_args,
                        "status": "PENDING_APPROVAL",
                        "prompt": gate["message"]
                    })
                else:
                    result = await TOOL_REGISTRY[fn_name](**fn_args)
                    execution_plan.append({
                        "tool": fn_name,
                        "args": fn_args,
                        "status": "EXECUTED",
                        "result": result
                    })

    return {"transcript": req.transcript, "steps": execution_plan}
