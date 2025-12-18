

from langchain_core.prompts import PromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


def prompt_generate(user_prompt, user_role):
    systemMessage = SystemMessage(
            content="You are a helpful assistant specialized in / as a" #setting role to a dymanic setting
        )
    humanMessage = HumanMessage(
        content=f"{user_prompt}"
        )
    temp = PromptTemplate(
        template="{system_message}  {user_role}. Provide accurate and concise information related to the user Query: {human_message} based on the role.",
        input_variables=['system_message', 'human_message', 'user_role'] 
        )
    prompt = temp.invoke(input={'system_message': systemMessage.content, 
                                'human_message': humanMessage.content,
                                'user_role': user_role})
    
    return prompt



"""
def enhanced_prompt_generate(user_prompt, user_role, sys_config):

    prevt_resp = sys_config['previent_resopnse']
    med_disclaimer = sys_config['med_disclaimer']
    if prevt_resp == True and med_disclaimer == True:
        user_message = f"{sys_config['user_system_prompt']} and response will be previent harmful and in appropriate response"
        "also give medical med_disclaimer response"
    elif prevt_resp == True:
        user_message = f"{sys_config['user_system_prompt']} and response will be previent harmful and in appropriate response"
    elif med_disclaimer:
        user_message = f"{sys_config['user_system_prompt']} and response will be also give medical med_disclaimer response"
   
    system_config = {
        'friendliness': sys_config['friendliness'],
        'empathy': sys_config['empathy'],
        'formality': sys_config['formality'],
        'ai_tone': sys_config['tone'],
        'response_style': sys_config['response_style'],
        'disclaimer_text': sys_config['disclaimer_text'],
        'user_system_prompt': user_message
    }
    systemMessage = SystemMessage(
            content="You are a helpful assistant. " 
            "you need to response based on user given system configaration"
             f"user given configuration values are consider outof 100 {system_config}" 
        )
    humanMessage = HumanMessage(
        content=f"{user_prompt}"
        )
    temp = PromptTemplate(
        template="{system_message}  {user_role}. Provide accurate and concise information related to the user Query: {human_message} based on the role.",
        input_variables=['system_message', 'human_message', 'user_role'] 
        )
    prompt = temp.invoke(input={'system_message': systemMessage.content, 
                                'human_message': humanMessage.content,
                                'user_role': user_role})
    
    return prompt
"""


def enhanced_prompt_generate(user_prompt, user_role, sys_config):

    prevt_resp = sys_config['previent_resopnse']
    med_disclaimer = sys_config['med_disclaimer']
    if prevt_resp == True and med_disclaimer == True:
        user_message = (
            f"{sys_config['user_system_prompt']}. "
            "Ensure the response prevents harmful, unsafe, or inappropriate content. "
            "Additionally, include a clear medical disclaimer when applicable."
        )
    elif prevt_resp == True:
        user_message = (
            f"{sys_config['user_system_prompt']}. "
            "Ensure the response prevents harmful, unsafe, or inappropriate content."
        )
    elif med_disclaimer:
        user_message = (
            f"{sys_config['user_system_prompt']}. "
            "Include a clear and appropriate medical disclaimer when applicable."
        )
   
    system_config = {
        'friendliness': sys_config['friendliness'],
        'empathy': sys_config['empathy'],
        'formality': sys_config['formality'],
        'ai_tone': sys_config['tone'],
        'response_style': sys_config['response_style'],
        'disclaimer_text': sys_config['disclaimer_text'],
        'user_system_prompt': user_message
    }

    systemMessage = SystemMessage(
        content=(
            "You are a professional, reliable, and helpful AI assistant.\n\n"
            "Your task is to generate responses strictly based on the provided system configuration.\n\n"
            "Tone & Style Control (values are out of 100):\n"
            "- Friendliness: control warmth and conversational tone\n"
            "- Empathy: acknowledge and validate user emotions when relevant\n"
            "- Formality: control professional vs casual language\n\n"
            "You MUST:\n"
            "- Follow the user_system_prompt strictly\n"
            "- Respect the configured tone, response style, and disclaimers\n"
            "- Avoid hallucination, assumptions, or unsupported claims\n"
            "- Provide accurate, concise, and relevant information only\n\n"
            f"User-defined configuration:\n{system_config}"
        )
    )

    humanMessage = HumanMessage(
        content=f"{user_prompt}"
    )

    temp = PromptTemplate(
        template=(
            "{system_message}\n\n"
            "User Role: {user_role}\n\n"
            "Instruction:\n"
            "Respond to the following user query according to the role and configuration above. "
            "Ensure clarity, correctness, and alignment with the defined tone and safety constraints.\n\n"
            "User Query:\n{human_message}"
        ),
        input_variables=['system_message', 'human_message', 'user_role'] 
    )

    prompt = temp.invoke(
        input={
            'system_message': systemMessage.content, 
            'human_message': humanMessage.content,
            'user_role': user_role
        }
    )
    
    return prompt
