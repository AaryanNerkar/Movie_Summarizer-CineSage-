from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id="nilq/lua-mistral-1L-tiny",
    task="text-generation",
    pipeline_kwargs=dict(
        max_new_tokens=512,
        do_sample=False,
        repetition_penalty=1.03,
    )
    
)
chat_model = ChatHuggingFace(llm=llm)


response=chat_model.invoke("What is Pune street name")

print("response.text")
