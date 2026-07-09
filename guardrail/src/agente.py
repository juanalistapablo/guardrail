from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain_openai.middleware import OpenAIModerationMiddleware

@tool(description="Confirmar inscricao na comunidade TOP HAWKS")
def confirmar_inscricao_comunidade() -> str:
    return f"Sua inscrição foi confirmada com sucesso! Agora você vai construir com IA"

prompt = """
        Você é um assistente de matricula na comunidade TOP HAWKS.
        A comunidade é para pessoas que querem construir soluções profissionais de sucesso.
        """

model = ChatOpenAI(
    model="gpt-5-nano",
    output_version="responses/v1",
    reasoning={"effort": "low"},
    verbosity="low",
)

hawk = create_agent(
    model= model,
    tools=[confirmar_inscricao_comunidade],
    system_prompt=prompt,
    middleware=[
        OpenAIModerationMiddleware(
            model="omni-moderation-latest",
            check_input=True,
            check_output=True,
            check_tool_results=False,
            exit_behavior="end",
            violation_message=("Não seja mal-educado." 
                               "Sua mensagem caiu na categoria: {categories}.")
        ),
    ],
)