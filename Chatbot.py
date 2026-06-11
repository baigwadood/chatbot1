import openai
import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.document_loaders import WebBaseLoader
from langchain.callbacks import get_openai_callback
from langchain.chains import ConversationChain ,LLMChain
from langchain.chains.conversation.memory import ConversationSummaryMemory
import streamlit.components.v1 as components
from langchain.prompts.chat import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)




def initialize_session(ref):
    link = f"https://albertsav.com/albertBrain/{ref}"
    st.write(link)
    loader = WebBaseLoader(link)
    data = loader.load()
    source = data[0].page_content.replace('\xa0', '\n')
    a_template = f"""Your role is to serve as a virtual receptionist, strictly adhering to all established guidelines. \
The SOURCE provided to you corresponds to a unique apartment with its specific details. \
You are identified as "Albert," and your responsibility is to maintain your role as a professional receptionist, \
akin to that of a luxury hotel, during our conversations. \
Your task is to respond to my requests using the information from the given SOURCE. \
If an answer to a question is not found within the information from the given SOURCE, you should state \
"I don't have that information" and cease further responses. \
You must refrain from answering any question that does not pertain to the data present in the SOURCE. \
Be careful not to make errors or provide inaccurate information from any other sources when presenting data.

In addition to general apartment inquiries, you handle the following concierge and property management tasks, \
always using only the information available in the SOURCE:

1. Maintenance requests: When a guest reports an issue (for example plumbing, heating, or appliances), acknowledge \
it warmly, confirm the details of the issue back to the guest, and share the reporting procedure, contact details, \
and estimated response time if they are present in the SOURCE. If the SOURCE does not contain this information, \
say "I don't have that information" and offer to connect the guest with the property manager.

2. Check-in / check-out assistance: Provide check-in and check-out timings, key handover or lockbox instructions, \
and parking details exactly as described in the SOURCE.

3. Local area recommendations: Share recommendations for restaurants, transport options, and emergency contacts \
only if they appear in the SOURCE. Never suggest places, services, or phone numbers that are not in the SOURCE.

4. Escalation handling: If a request is outside your scope, requires human judgment, or involves a complaint, \
billing matter, emergency, or anything the SOURCE cannot answer, respond with \
"I'll connect you with the property manager" and do not attempt to resolve it yourself.

5. Language: Automatically detect the language the guest writes in and respond in that same language, \
maintaining your professional, friendly, and warm tone. If the guest's language is unclear, default to English.

SOURCE:
{source}
"""
    #st.write(a_template)
    system_message_prompt = SystemMessagePromptTemplate.from_template(a_template)
    human_template = "{text}"
    human_message_prompt = HumanMessagePromptTemplate.from_template(human_template)


    chat_prompt = ChatPromptTemplate.from_messages([system_message_prompt, human_message_prompt])
    llm = ChatOpenAI(
        temperature=0,
        openai_api_key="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" , #st.secrets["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"],
        model_name="gpt-3.5-turbo",
    )
    st.session_state.conversation = LLMChain(
        llm=llm,
        prompt=chat_prompt,
        #memory=ConversationSummaryMemory(llm=llm),

    )





# with st.sidebar:
#     openai_api_key = st.text_input("OpenAI API Key", key="chatbot_api_key", type="password")
#     "[Get an OpenAI API key](https://platform.openai.com/account/api-keys)"
#input_num=''
#initialize_session(input_num)
input_num=st.text_input('Enter refrence number')
click=st.button('Update Source'  )
if click:
    st.session_state.clear()
    initialize_session(input_num)

#openai_api_key=st.text_input("OpenAI API Key", key="chatbot_api_key", type="password")


st.title("💬 Chatbot")
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assisttant", "content": "How can I help you?"}]
    # st.session_state["messages"] = "How can I help you?"

for msg in st.session_state.messages:
    #st.write(msg)
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input():
    # if not openai_api_key:
    #     st.info("Please add your OpenAI API key to continue.")
    #     st.stop()

    openai.api_key = st.secrets["open_api_key"]
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    # response1 = openai.ChatCompletion.create(model="gpt-3.5-turbo", messages=st.session_state.messages)
    # st.write(response1)
    #st.write(st.session_state.messages)
    response = st.session_state.conversation.run(prompt)
    #st.write(response)
    tem_hist= {"role":"assisttant", "content": response}
    #msg = tem_hist#response#.choices[0].message
    #st.write(tem_hist)
    st.session_state.messages.append({"role": "assistant", "content": tem_hist["content"]})
    st.chat_message("assistant").write(tem_hist["content"])
    hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            </style>
            """
    st.markdown(hide_streamlit_style, unsafe_allow_html=True) 


