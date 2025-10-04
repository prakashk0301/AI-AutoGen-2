# 🤖 Multi-Agent Triage Support System (AG2/AutoGen)

This repository demonstrates an autonomous customer support system built using a multi-agent framework. It leverages the **Group Chat** pattern and the **`AutoPattern`** to intelligently triage user queries to specialized agents.

<img width="3840" height="3344" alt="Untitled diagram _ Mermaid Chart-2025-10-04-064330" src="https://github.com/user-attachments/assets/7be88305-2efb-4536-a18f-7478fbd86acc" />


## 🧠 The Workflow

The system simulates a customer support team with specialized roles:
1.  **Triage Agent**: Analyzes the initial user query (e.g., "My laptop is crashing.") and decides if it is a technical issue or a general question.
2.  **Group Chat Manager (AutoPattern)**: Orchestrates the conversation by automatically selecting the correct specialized agent based on the Triage Agent's analysis and the agents' descriptions.
3.  **Tech Agent**: Handles technical problems (bugs, hardware issues).
4.  **General Agent**: Handles non-technical inquiries (billing, account info, product details).

This setup ensures that the most qualified agent handles the user's request efficiently.

## 🚀 Getting Started

### Prerequisites


* Python 3.10+
* An API key for an LLM provider (e.g., OpenAI).

### 1. Setup Environment

Clone the repository and install the dependencies:

```bash
git clone [https://github.com/YourUsername/multi-agent-triage-support.git](https://github.com/YourUsername/multi-agent-triage-support.git)
cd multi-agent-triage-support
pip install -r requirements.txt
