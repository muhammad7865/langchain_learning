from langchain_openai import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.chains import SimpleSequentialChain
from langchain.chains import SequentialChain


llm = OpenAI(temperature=0.7)

def generate_restaurant(cuisine):
    #chain 1
    prompt_template = PromptTemplate(
        input_variables=["cuisine"],
        template="What is a good restaurant in {cuisine}"
    )
    name_chain= LLMChain(llm=llm, prompt=prompt_template,output_key="restaurant")

    #chain 2
    prompt_template2 = PromptTemplate(
        input_variables=["restaurant"],
        template="Suggest me some good food items for {restaurant}, return it as a list"
    )
    menu_chain= LLMChain(llm=llm, prompt=prompt_template2,output_key="menu")

    chain = SequentialChain(chains=[name_chain,menu_chain],input_variables=["cuisine"],output_variables=["restaurant","menu"])

    response = chain({"cuisine":cuisine})
    return response
    
if __name__ == "__main__":
    print(generate_restaurant("italian"))