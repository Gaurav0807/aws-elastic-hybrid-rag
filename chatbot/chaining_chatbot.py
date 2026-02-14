from langchain_aws import ChatBedrock
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template="Generate 5 interesting about facts about {topic}",
    input_variables=["topic"]
)

prompt_refine = PromptTemplate(
    template="Refine  contenet make it to 2 lines :\n\n{text}",
    input_variables=["text"]
)

model = ChatBedrock(
    model_id="anthropic.claude-3-haiku-20240307-v1:0",
    region_name="us-east-1",
    model_kwargs={ 
        "max_tokens": 300
    }
)

prompt_summary = PromptTemplate(
    template="Summarize {topic} in 3 bullet points.",
    input_variables=["topic"]
)

prompt_pros_cons = PromptTemplate(
    template="List pros and cons of {topic}.",
    input_variables=["topic"]
)


parser = StrOutputParser()


# chain = prompt | model | parser #Simple Chain

#Sequential Chain
from langchain_core.runnables import RunnableLambda, RunnableParallel, RunnableBranch
# chain = (
#     prompt
#     | model
#     | parser
#     | RunnableLambda(lambda x: {"text": x})
#     | prompt_refine
#     | model
#     | parser
# )

#Parallel Chain

# chain = RunnableParallel(
#     summary=prompt_summary | model | parser,
#     pros_cons=prompt_pros_cons | model | parser,
# )

# result = chain.invoke({"topic":"AI future for IT Employee"})
# print(result)

# chain.get_graph().print_ascii()



#Conditional Chain

prompt_tech = PromptTemplate(
    template="Explain {topic} with technical depth for engineers.",
    input_variables=["topic"]
)

prompt_simple = PromptTemplate(
    template="Explain {topic} in very simple terms for beginners.",
    input_variables=["topic"]
)

conditional_chain = RunnableBranch(
    (lambda x: "engineer" in x["audience"].lower(), prompt_tech | model | parser),
    (lambda x: "beginner" in x["audience"].lower(), prompt_simple | model | parser),
    prompt_simple | model | parser  # default
)

print(conditional_chain.invoke({"topic": "Kafka", "audience": "engineer"}))
print(conditional_chain.invoke({"topic": "Kafka", "audience": "beginner"}))

conditional_chain.get_graph().print_ascii()