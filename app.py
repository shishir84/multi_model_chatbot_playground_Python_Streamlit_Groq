import streamlit as st
from groq import Groq

client = Groq(
    api_key=st.secrets["GROQ_API_KEY"],
)

st.title("Compare AI Model", anchor=False)

st.subheader("Compare AI models side by side", anchor=False, divider="red")


# ==================== sidebar =====================
st.sidebar.markdown("## Parameters")
st.sidebar.divider()

# making side bar  UO
temp = st.sidebar.slider("Temperature", 0.0, 1.0, value=0.5)
max_tokens = st.sidebar.slider("Max Tokens", 0, 4096, value=1024)
stream = st.sidebar.toggle("Stream", value=True)
json_mode = st.sidebar.toggle("Json Mode", value=False)

st.sidebar.markdown("### Advance Parameters")
st.sidebar.divider()
top_p = st.sidebar.slider("Top P", 0.0, 1.0, value=1.0)
stop_seq = st.sidebar.text_input("Stop Sequence", value="100")


# ================================= Session Data -------------------
if "messages_a" not in st.session_state:
    st.session_state.messages_a = []  
if "messages_b" not in st.session_state:
    st.session_state.messages_b = []      


# ===================== model UI ------------------
colA, colB = st.columns(2)
with colA:
    model_a = st.selectbox("Model A", ["llama-3.1-8b-instant", "gemma2-9b-it", "groq/compound-mini", "deepseek-r1-distill-llama-70b"], index=0, key="model_a")

with colB:
    model_b = st.selectbox("Model B", ["llama-3.1-8b-instant", "gemma2-9b-it", "groq/compound-mini", "deepseek-r1-distill-llama-70b"], index=1, key="model_b")

# ================= helper --------------------------
def handle_user_prompt(newPrompt):
    """ functions adds the user's prompt as a user message"""
    st.session_state["messages_a"].append({"role": "user", "content": newPrompt})   
    st.session_state["messages_b"].append({"role": "user", "content": newPrompt})


# render message in col1 and col2
def render_message(model):
    model_msg = "messages_" + model.split("_")[1]
    if len(st.session_state[model_msg]) > 0:
        for message in st.session_state[model_msg]:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                            

def get_completion(model_name, model_key="a"):
    """
    create a completion from the groq api using model, message and parametes
    """
    messages = st.session_state["messages_" + model_key]
    if len(messages) == 0 or messages[-1]["role"] == "assistant":
        return
        
    try:
        chat_completion = client.chat.completions.create(
            messages=messages,
            model=model_name,
            temperature=temp,
            max_tokens=max_tokens,
            top_p=top_p,
            stop=stop_seq,
            stream=stream,
            response_format={"type": "json"} if json_mode else None,
        )

        full_msg = ""
        if stream:
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                for chunk in chat_completion:
                    if chunk.choices[0].delta.content is not None:
                        full_msg += chunk.choices[0].delta.content
                        message_placeholder.write(full_msg)

                # add the response to the list of messages
                st.session_state["messages_" + model_key].append(
                    {"role": "assistant", "content": full_msg}
                )
        else:
           with st.spinner("Generating...."):
               message_placeholder = st.empty()
               message_placeholder.write(chat_completion.choices[0].message.content)
               st.session_state["messages_" + model_key].append(
                   {"role": "assistant", "content": chat_completion.choices[0].message.content}
               )

        #return chat_completion.choices[0].message.content
    except Exception as e:
        st.error(e)
        return None


# ========================= chat UI =========================
st.divider()
col1, col2 = st.columns(2)

if prompt := st.chat_input("Ask me anything"):
    handle_user_prompt(prompt)

with col1.container(border=True, height=500):
    render_message("model_a")
    get_completion(model_a, "a")
with col2.container(border=True, height=500):
    render_message("model_b")
    get_completion(model_b, "b")

print("SESSION STATE", st.session_state)





