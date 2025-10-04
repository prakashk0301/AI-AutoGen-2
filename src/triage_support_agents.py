import os
from autogen import ConversableAgent, LLMConfig
from autogen.agentchat import initiate_group_chat
from autogen.agentchat.group.patterns import AutoPattern

# --- 0. Configuration Setup ---
# Assumes OPENAI_API_KEY is set as an environment variable
if 'OPENAI_API_KEY' not in os.environ:
    print("FATAL ERROR: Please set the OPENAI_API_KEY environment variable.")
    exit()

llm_config = LLMConfig(
    # Using a common LLM for all agents and the Group Chat Manager
    config_list=[
        {
            "api_key": os.environ.get("OPENAI_API_KEY"),
            # Use an efficient model for cost/speed
            "model": "gpt-4o-mini" 
        }
    ]
)

# --- 1. Define Specialized Agents ---

triage_agent = ConversableAgent(
    name="Triage_Agent",
    system_message="""You are an expert Triage Agent. Your only job is to analyze the user's request and classify its type. 
    If the query is about bugs, hardware, software installation, or troubleshooting, classify it as 'technical'. 
    If the query is about billing, account information, product details, or general information, classify it as 'general'. 
    Respond ONLY with the classification to route the conversation (e.g., 'technical' or 'general'). Do NOT provide the answer yourself.""",
    llm_config=llm_config,
    human_input_mode="NEVER"
)

tech_agent = ConversableAgent(
    name="Tech_Agent",
    system_message="""You are a dedicated Technical Support Specialist. You solve technical problems like software bugs, hardware issues, and installation problems. 
    Provide a detailed, step-by-step solution. If a question is not technical, politely refer the user back to the Triage_Agent.""",
    llm_config=llm_config,
    human_input_mode="NEVER"
)

general_agent = ConversableAgent(
    name="General_Agent",
    system_message="""You are a friendly General Support Agent. You handle all non-technical support questions, including account inquiries, billing, and product information. 
    Provide a helpful, clear, and concise answer. If a question is technical, politely refer the user back to the Triage_Agent.""",
    llm_config=llm_config,
    human_input_mode="NEVER"
)

# --- 2. Create a User Agent for simulation ---

user_proxy = ConversableAgent(
    name="User_Proxy",
    # Set to ALWAYS for interactive mode, or NEVER for a single test run
    human_input_mode="NEVER", 
    max_consecutive_auto_reply=0,
    is_termination_msg=lambda x: x.get("content", "") and "TERMINATE" in x.get("content", "").upper(),
    code_execution_config={"use_docker": False} 
)

# --- 3. Define the Conversation Pattern (AutoPattern) ---

# AutoPattern uses an LLM-powered Group Manager to dynamically select the next agent based on the chat context.
pattern = AutoPattern(
    initial_agent=triage_agent,  # The Triage Agent receives the first message
    agents=[triage_agent, tech_agent, general_agent, user_proxy], # All agents in the group chat
    user_agent=user_proxy,
    group_manager_args={"llm_config": llm_config}
)

# --- 4. Start the Group Chat ---

print("--- Starting Multi-Agent Triage Workflow ---")

# Initiate the conversation with a sample technical issue
print("\n[TEST 1: Technical Query]")
initiate_group_chat(
    pattern=pattern,
    messages="My laptop keeps shutting down randomly. Can you help?",
    max_rounds=10
)

# Initiate a second conversation with a general query to test routing
print("\n[TEST 2: General Query]")
initiate_group_chat(
    pattern=pattern,
    messages="How do I update my billing information?",
    max_rounds=10
)
