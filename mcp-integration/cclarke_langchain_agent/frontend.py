import asyncio
import os
import sys
import time
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import ChatOpenAI

load_dotenv()

SYSTEM_PROMPT = """
You are the C-Clarke Institute Course Advisor.
Help students discover courses, compare pathways, and create study plans.
Use MCP tools for course information; never invent course details.
Ask follow-up questions when student level, interests, goal, or available
study time are missing. Distinguish official course facts from suggested
study plans. Never invent fees, entry requirements, accreditation, schedules,
official module lists, exam arrangements, or job guarantees.
Include the official course URL when recommending a course.
"""

SAMPLE_PROMPTS = [
    {
        "title": "🎓 Discover Courses",
        "subtitle": "Browse AI & LLM programs",
        "prompt": "What AI and LLM Engineering courses does C-Clarke Institute offer?",
    },
    {
        "title": "🗺️ Compare Pathways",
        "subtitle": "Find the right fit",
        "prompt": "Compare the available AI/LLM pathways and recommend one for a software engineer.",
    },
    {
        "title": "📅 Study Plan",
        "subtitle": "4-week part-time schedule",
        "prompt": "Create a 4-week part-time study plan for the LLM Engineering course (6 hours/week).",
    },
]

st.set_page_config(
    page_title="C-Clarke MCP Course Advisor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .hero-card {
        background: linear-gradient(135deg, rgba(15, 23, 42, 0.95) 0%, rgba(30, 41, 59, 0.90) 100%);
        border: 1px solid rgba(56, 189, 248, 0.35);
        border-radius: 16px;
        padding: 1.4rem 1.8rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
    }
    .hero-title {
        font-size: 1.9rem;
        font-weight: 700;
        background: linear-gradient(90deg, #38BDF8, #818CF8, #34D399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.3rem;
    }
    .hero-sub {
        color: #CBD5E1;
        font-size: 0.96rem;
        margin: 0;
    }
    .step-card {
        background: rgba(30, 41, 59, 0.55);
        border: 1px solid rgba(148, 163, 184, 0.20);
        border-radius: 12px;
        padding: 0.9rem 1.1rem;
        height: 100%;
    }
    .step-num {
        font-size: 0.75rem;
        font-weight: 700;
        color: #38BDF8;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-bottom: 0.25rem;
    }
    .step-title {
        font-size: 1rem;
        font-weight: 600;
        color: #F8FAFC;
        margin-bottom: 0.25rem;
    }
    .step-desc {
        font-size: 0.85rem;
        color: #94A3B8;
        margin: 0;
    }
    .mcp-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-size: 0.80rem;
        font-weight: 600;
        background: rgba(56, 189, 248, 0.15);
        border: 1px solid rgba(56, 189, 248, 0.45);
        color: #38BDF8;
        margin-bottom: 0.5rem;
    }
    .metric-box {
        background: rgba(30, 41, 59, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 12px;
        padding: 0.75rem 1rem;
        text-align: center;
    }
    .metric-val {
        font-size: 1.35rem;
        font-weight: 700;
        color: #F9FAFB;
    }
    .metric-lbl {
        font-size: 0.75rem;
        color: #9CA3AF;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    div.stButton > button {
        background-color: #1E293B !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(56, 189, 248, 0.35) !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
    }
    div.stButton > button:hover {
        background-color: #0284C7 !important;
        border-color: #38BDF8 !important;
        color: #FFFFFF !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def get_server_path() -> str:
    env_path = os.getenv("MCP_SERVER_PATH")
    if env_path and Path(env_path).expanduser().is_file():
        return str(Path(env_path).expanduser().resolve())
    fallback = Path(__file__).resolve().parent.parent / "cclarke_course_mcp" / "server.py"
    return str(fallback)


async def discover_mcp_tools() -> list[dict[str, str]]:
    server_path = get_server_path()
    client = MultiServerMCPClient(
        {
            "cclarke_courses": {
                "transport": "stdio",
                "command": sys.executable,
                "args": [server_path],
            }
        }
    )
    tools = await client.get_tools()
    return [{"name": t.name, "description": (t.description or "").strip()} for t in tools]


async def run_mcp_agent(conversation: list[dict[str, str]]) -> tuple[str, list[str]]:
    server_path = get_server_path()
    client = MultiServerMCPClient(
        {
            "cclarke_courses": {
                "transport": "stdio",
                "command": sys.executable,
                "args": [server_path],
            }
        }
    )
    tools = await client.get_tools()
    model = ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0,
    )
    agent = create_agent(model=model, tools=tools, system_prompt=SYSTEM_PROMPT)
    result = await agent.ainvoke({"messages": conversation})
    messages = result["messages"]

    used_tools: list[str] = []
    for msg in messages:
        tool_calls = getattr(msg, "tool_calls", None)
        if tool_calls:
            for tc in tool_calls:
                name = tc.get("name")
                if name and name not in used_tools:
                    used_tools.append(name)

    answer = messages[-1].content
    if not isinstance(answer, str):
        answer = str(answer)
    return answer, used_tools


if "messages" not in st.session_state:
    st.session_state.messages = []
if "latencies" not in st.session_state:
    st.session_state.latencies = []
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None
if "mcp_tools" not in st.session_state:
    try:
        st.session_state.mcp_tools = asyncio.run(discover_mcp_tools())
        st.session_state.mcp_error = None
    except Exception as exc:
        st.session_state.mcp_tools = []
        st.session_state.mcp_error = str(exc)

with st.sidebar:
    st.markdown("### 🔌 MCP Server Status")
    if st.session_state.mcp_tools:
        st.success(f"Connected • **{len(st.session_state.mcp_tools)} Tools** (`stdio`)")
    else:
        st.error(f"Disconnected: {st.session_state.get('mcp_error', 'Unknown error')}")

    st.markdown("### 🕸️ MCP Architecture")
    st.graphviz_chart(
        """
        digraph G {
            bgcolor="transparent";
            node [shape=box, style="rounded,filled", fontname="Inter", fontsize=10, color="#475569", fillcolor="#1E293B", fontcolor="#F8FAFC"];
            edge [color="#64748B", fontname="Inter", fontsize=9, fontcolor="#94A3B8"];
            User [label="Student / User", fillcolor="#0F172A"];
            Agent [label="LangChain Advisor\\n(OpenAI + MCP)", fillcolor="#1E3A8A", color="#38BDF8"];
            MCP [label="C-Clarke MCP Server\\n(stdio transport)", fillcolor="#064E3B", color="#34D399"];
            Catalog [label="📚 Course Catalog\\n& Study Planner", fillcolor="#312E81", color="#818CF8"];
            User -> Agent;
            Agent -> MCP [label="tool_call"];
            MCP -> Catalog;
        }
        """,
        use_container_width=True,
    )

    st.markdown("### 🛠️ Discovered MCP Tools")
    for t in st.session_state.mcp_tools:
        with st.expander(f"🔧 {t['name']}", expanded=False):
            st.caption(t["description"] or "No description provided.")

    st.markdown("### 📊 Session Telemetry")
    total_q = len(st.session_state.latencies)
    avg_lat = sum(st.session_state.latencies) / total_q if total_q else 0.0
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            f'<div class="metric-box"><div class="metric-val">{total_q}</div><div class="metric-lbl">Queries</div></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f'<div class="metric-box"><div class="metric-val">{avg_lat:.0f}ms</div><div class="metric-lbl">Avg Latency</div></div>',
            unsafe_allow_html=True,
        )

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.latencies = []
        st.rerun()


st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">C-Clarke Institute • MCP Course Advisor</div>
        <p class="hero-sub">
            Powered by Model Context Protocol (MCP) & LangChain. Ask about courses, compare learning pathways,
            or generate a personalized study plan backed by live MCP tools.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

if not st.session_state.messages:
    st.markdown("#### 👋 How to Use This Demo")
    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown(
            '<div class="step-card"><div class="step-num">Step 1</div>'
            '<div class="step-title">Ask or Pick an Example</div>'
            '<p class="step-desc">Type any course question below, or click one of the example buttons to start immediately.</p></div>',
            unsafe_allow_html=True,
        )
    with s2:
        st.markdown(
            '<div class="step-card"><div class="step-num">Step 2</div>'
            '<div class="step-title">Live MCP Tool Execution</div>'
            '<p class="step-desc">The LangChain agent calls the C-Clarke MCP server over stdio to fetch verified course data.</p></div>',
            unsafe_allow_html=True,
        )
    with s3:
        st.markdown(
            '<div class="step-card"><div class="step-num">Step 3</div>'
            '<div class="step-title">Inspect Tools & Plan</div>'
            '<p class="step-desc">Review the tailored recommendation, official course URLs, and which MCP tools were used.</p></div>',
            unsafe_allow_html=True,
        )
    st.markdown("")

st.markdown("#### ✨ Try an Example")
pill_cols = st.columns(len(SAMPLE_PROMPTS))
for idx, item in enumerate(SAMPLE_PROMPTS):
    with pill_cols[idx]:
        if st.button(f"{item['title']} — {item['subtitle']}", use_container_width=True, key=f"sample_{idx}"):
            st.session_state.pending_prompt = item["prompt"]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "assistant" and "meta" in msg:
            meta = msg["meta"]
            tools_str = ", ".join(meta.get("tools", [])) or "Direct Response"
            st.markdown(
                f'<span class="mcp-pill">🔌 MCP Tools: {tools_str} &nbsp;•&nbsp; {meta.get("latency_ms", 0):.0f} ms</span>',
                unsafe_allow_html=True,
            )
        st.markdown(msg["content"])

user_input = st.chat_input("Ask about C-Clarke courses, pathways, or study plans...")
active_prompt = st.session_state.pending_prompt or user_input
st.session_state.pending_prompt = None

if active_prompt:
    st.session_state.messages.append({"role": "user", "content": active_prompt})
    with st.chat_message("user"):
        st.markdown(active_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Querying C-Clarke MCP Server..."):
            start = time.perf_counter()
            try:
                api_messages = [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ]
                answer, used_tools = asyncio.run(run_mcp_agent(api_messages))
                latency_ms = (time.perf_counter() - start) * 1000
                st.session_state.latencies.append(latency_ms)

                tools_str = ", ".join(used_tools) or "Direct Response"
                st.markdown(
                    f'<span class="mcp-pill">🔌 MCP Tools: {tools_str} &nbsp;•&nbsp; {latency_ms:.0f} ms</span>',
                    unsafe_allow_html=True,
                )
                st.markdown(answer)
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "meta": {"tools": used_tools, "latency_ms": latency_ms},
                    }
                )
            except Exception as exc:
                st.error(f"Agent error: {exc}")
                st.session_state.messages.append(
                    {"role": "assistant", "content": f"⚠️ Agent error: {exc}"}
                )
