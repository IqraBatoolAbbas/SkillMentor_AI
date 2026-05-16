import gradio as gr
import os
import json

from modules.ai_engine import ask_ai
from modules.file_reader import extract_text

# ====================================
# CSS
# ====================================

with open("assets/styles.css", "r", encoding="utf-8") as f:
    custom_css = f.read()



uploaded_notes = ""


# ====================================
# MAIN CHAT FUNCTION
# ====================================

def mentor_chat(message, history, uploaded_file):

    global uploaded_notes

    # ====================================
    # EMPTY HISTORY
    # ====================================

    if history is None:
        history = []

    # ====================================
    # EMPTY MESSAGE
    # ====================================

    if message.strip() == "":
        return history, ""

    # ====================================
    # READ NOTES
    # ====================================

    if uploaded_file is not None:

        try:
            uploaded_notes = extract_text(uploaded_file)

        except Exception as e:

            uploaded_notes = f"""
            Error reading uploaded file:

            {str(e)}
            """

    # ====================================
    # CHAT MEMORY
    # ====================================

    conversation = ""

    for chat in history:

        role = chat["role"]
        content = chat["content"]

        conversation += f"""

        {role}:
        {content}

        """

    # ====================================
    # AI PROMPT
    # ====================================

    prompt = f"""
    You are SkillMentor AI.

    Previous Conversation:
    {conversation}

    Uploaded Notes:
    {uploaded_notes}

    Current User Message:
    {message}

    ==================================

    You can:
    - teach coding
    - explain concepts
    - generate quizzes
    - create MCQs
    - interview preparation
    - career guidance
    - roadmap creation
    - entry test preparation
    - explain uploaded notes
    - evaluate answers
    - help students professionally

    ==================================

    IMPORTANT RULES:

    If topic is coding:
    ALWAYS include:
    1. Simple explanation
    2. Real-world example
    3. Code example
    4. Step-by-step breakdown
    5. Common mistakes
    6. Mini practice task

    If uploaded notes exist:
    explain from uploaded notes first.

    Be conversational.
    Be mentor-like.
    """

    # ====================================
    # AI RESPONSE
    # ====================================

    try:

        response = ask_ai(prompt)

    except Exception as e:

        response = f"""
        ❌ AI Error:

        {str(e)}
        """
    history.append({
        "role": "user",
        "content": message
    })

    history.append({
        "role": "assistant",
        "content": response
    })

    return history, ""

   
# ====================================
# CLEAR CHAT
# ====================================

def clear_chat():
    return []

# ====================================
# UI
# ====================================

with gr.Blocks() as demo:

    # ====================================
    # HEADER
    # ====================================

    gr.Markdown("""
    # 🧠 SkillMentor AI

    ### AI Learning Operating System
    """)

    with gr.Row():

        # ====================================
        # SIDEBAR
        # ====================================

        with gr.Column(scale=1, elem_classes="sidebar"):

            gr.Markdown("""
            # 📚 Modules
            """)

            gr.Button("💬 AI Mentor")
            gr.Button("📘 Deep Learning")
            gr.Button("🧩 Practice")
            gr.Button("📝 Assessment")
            gr.Button("🎯 Interviews")
            gr.Button("🚀 Career Guidance")
            gr.Button("📚 Entry Test Prep")
            gr.Button("☁ Study Cloud")

            gr.Markdown("---")

            gr.Markdown("""
            ### 🔥 Learning Streak
            15 Days

            ### ⚡ XP Points
            2400 XP

            ### 📚 Skills Learned
            8 Skills
            """)


        # ====================================
        # MAIN PANEL
        # ====================================

        with gr.Column(scale=4, elem_classes="main-panel"):

            gr.Markdown("""
            ## 💬 AI Mentor Chat
            """)

            chatbot = gr.Chatbot(
                
                height=600
                
            
            )

            uploaded_file = gr.File(
                label="📄 Upload Notes / PDF / PPT / DOCX"
            )

            msg = gr.Textbox(
                label="Ask Anything",
                placeholder="""
Examples:
- Explain Python OOP
- Create HTML quiz
- Help me prepare for MDCAT
- Explain my uploaded notes
- Take my interview
- Generate coding questions
"""
            )

            with gr.Row():

                send_btn = gr.Button("🚀 Send")

                clear_btn = gr.Button("🗑 Clear Chat")

                

            # ====================================
            # BUTTON EVENTS
            # ====================================

            send_btn.click(
                mentor_chat,
                inputs=[msg, chatbot, uploaded_file],
                outputs=[chatbot, msg]
            )

            msg.submit(
                mentor_chat,
                inputs=[msg, chatbot, uploaded_file],
                outputs=[chatbot, msg]
            )

            clear_btn.click(
                clear_chat,
                outputs=chatbot
            )

            

# ====================================
# LAUNCH
# ====================================

demo.launch(
    share=False,
    debug=True,
    
)